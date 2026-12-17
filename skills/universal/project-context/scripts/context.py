#!/usr/bin/env python3
"""Project Context 0.1.0 — Python 3.10+, standard library only.

No source text is emitted. A model/maintainer authors the semantic summaries.
Per-module baselines prevent partial updates from acknowledging unrelated drift.
"""
import argparse
import contextlib
import fnmatch
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import uuid
from datetime import datetime, timezone

VERSION = '0.1.0'
CTX = '.project-context'
SKILL = Path(__file__).resolve().parents[1]
SKIP_DIRS = {'.git', '.hg', '.svn', CTX, '.agents', '.codex', 'node_modules',
             '.venv', 'venv', '__pycache__', 'dist', 'build', '.next', 'vendor'}
SECRET_NAMES = ('*.env*', '*.pem', '*.key', '*.pfx', '*.p12', '*credentials*',
                '*secrets*', 'auth.json', '*.kdbx', 'id_rsa*', 'id_ed25519*')
SECRET = re.compile(r'-----BEGIN .*PRIVATE KEY-----|\b(?:sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,})|'
                    r'(?i:bearer\s+[A-Za-z0-9_.-]{16,})|'
                    r'(?i:(?:password|senha|api[_-]?key|access[_-]?token|client[_-]?secret)'
                    r'["\s]*[:=]\s*["\']?[^\s"\'<>]{6,})')


def now():
    return datetime.now(timezone.utc).isoformat()


def digest(data):
    if not isinstance(data, bytes):
        data = json.dumps(data, sort_keys=True, ensure_ascii=False).encode('utf-8')
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def atomic(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + '.' + uuid.uuid4().hex + '.tmp')
    try:
        tmp.write_text(value, encoding='utf-8', newline='\n')
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)


def save(path, value):
    atomic(path, json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def safe(root, relative):
    rel = Path(relative)
    if rel.is_absolute() or '..' in rel.parts or not rel.parts:
        raise ValueError('Expected a relative path inside the project.')
    p = root / rel
    for ancestor in [p, *p.parents]:
        if ancestor == root:
            break
        if ancestor.is_symlink() or (hasattr(ancestor, 'is_junction') and ancestor.is_junction()):
            raise ValueError('Symlinks/junctions are not supported for context paths.')
    if not p.resolve().is_relative_to(root):
        raise ValueError('Path escapes project.')
    return p


def checked_text(text, limit):
    if not isinstance(text, str) or not text.strip() or len(text) > limit:
        raise ValueError('Empty text or context size budget exceeded.')
    if SECRET.search(text):
        raise ValueError('Possible secret detected; remove values before storing context.')
    return text.rstrip() + '\n'


def git(root, *args):
    try:
        r = subprocess.run(['git', '-C', str(root), *args], capture_output=True, timeout=30)
        return r.stdout.decode('utf-8', errors='surrogateescape') if r.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def config(root):
    cfg = read_json(safe(root, CTX + '/config.json'))
    if cfg.get('schema') != 1 or not isinstance(cfg.get('modules'), dict) or not cfg['modules']:
        raise ValueError('Invalid config schema/modules.')
    for name, spec in cfg['modules'].items():
        if not re.fullmatch('[a-z0-9][a-z0-9-]{0,63}', name):
            raise ValueError('Invalid module id.')
        for key in ('sources', 'keywords', 'depends_on'):
            if not isinstance(spec.get(key), list) or not all(isinstance(x, str) for x in spec[key]):
                raise ValueError('Module lists are required.')
        if spec.get('level') not in (2, 3):
            raise ValueError('Module level must be 2 or 3.')
        if set(spec['depends_on']) - cfg['modules'].keys():
            raise ValueError('Unknown module dependency.')
        for pattern in spec['sources']:
            if Path(pattern).is_absolute() or '..' in Path(pattern).parts or '\\' in pattern:
                raise ValueError('Source globs must be relative POSIX paths.')
    return cfg


def ignored(rel, cfg):
    parts = Path(rel).parts
    if any(p.lower() in SKIP_DIRS for p in parts):
        return True
    if any(fnmatch.fnmatchcase(parts[-1].lower(), p) for p in SECRET_NAMES):
        return True
    return any(fnmatch.fnmatchcase(rel, pat) for pat in cfg.get('exclude', []))


def scan(root, cfg, previous=None, strict=False):
    previous = previous or {}
    listing = git(root, 'ls-files', '--cached', '--others', '--exclude-standard', '-z')
    head = git(root, 'rev-parse', 'HEAD')
    forced = set()
    # Dirty tracked paths must be rehashed even if metadata was preserved.
    for args in [('diff', '--relative', '--name-only', '-z'), ('diff', '--cached', '--relative', '--name-only', '-z')]:
        result = git(root, *args) if listing is not None else None
        if result:
            forced.update(result.split('\0'))
    if listing is not None:
        candidates = set(listing.split('\0')) - {''}
        backend = 'git+sha256'
    else:
        candidates = set()
        for base, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = [d for d in dirs if d.lower() not in SKIP_DIRS and
                       not (Path(base) / d).is_symlink() and
                       not (hasattr(Path(base) / d, 'is_junction') and (Path(base) / d).is_junction())]
            candidates.update((Path(base) / f).relative_to(root).as_posix() for f in files)
        backend = 'filesystem+sha256'
    files = {}
    reads = byte_count = skipped = 0
    for rel in sorted(candidates):
        if ignored(rel, cfg):
            skipped += 1
            continue
        try:
            p = safe(root, rel)
        except ValueError:
            skipped += 1
            continue
        if not p.is_file():
            continue
        st = p.stat()
        if st.st_size > cfg.get('max_file_bytes', 2000000):
            skipped += 1
            continue
        sig = [st.st_size, st.st_mtime_ns, st.st_ctime_ns]
        old = previous.get(rel)
        if old and old['stat'] == sig and not strict and rel not in forced:
            h = old['sha256']
        else:
            data = p.read_bytes()
            after = p.stat()
            if [after.st_size, after.st_mtime_ns, after.st_ctime_ns] != sig:
                raise ValueError('File changed during scan; retry.')
            h = digest(data)
            reads += 1
            byte_count += len(data)
        files[rel] = {'sha256': h, 'stat': sig}
    return files, {'backend': backend, 'git_head': (head or '').strip() or None,
                   'files_enumerated': len(candidates), 'files_indexed': len(files),
                   'source_files_hashed': reads, 'source_bytes_hashed': byte_count,
                   'excluded_or_oversize': skipped, 'strict': strict}


def fingerprints(files):
    return {k: v['sha256'] for k, v in files.items()}


def module_sources(files, spec):
    return {p: row['sha256'] for p, row in files.items()
            if any(fnmatch.fnmatchcase(p, g) for g in spec['sources'])}


def changes(old, new):
    return sorted(p for p in old.keys() | new.keys() if old.get(p) != new.get(p))


def inspect(root, cfg, state, strict=False):
    if state.get('schema') != 1 or state.get('root') != str(root):
        raise ValueError('Context belongs to another root/schema. Use rebind after deliberate relocation.')
    files, metrics = scan(root, cfg, state['files'], strict)
    stale = {}
    for name, spec in cfg['modules'].items():
        old = state['modules'].get(name)
        reasons = []
        if not old:
            reasons.append('new-module')
        else:
            if old['status'] != 'confirmed':
                reasons.append('draft')
            if old['spec_hash'] != digest(spec):
                reasons.append('mapping-changed')
            dependency_hashes = {d: state['modules'].get(d, {}).get('doc_hash') for d in spec['depends_on']}
            if old.get('dependency_hashes', {}) != dependency_hashes:
                reasons.append('dependency-document-changed')
            delta = changes(old['sources'], module_sources(files, spec))
            if delta:
                reasons.append('sources-changed')
            p = safe(root, f'{CTX}/modules/{name}.md')
            if not p.is_file() or digest(p.read_bytes()) != old['doc_hash']:
                reasons.append('document-changed-or-missing')
        if reasons:
            stale[name] = {'reasons': reasons,
                           'changed_sources': changes(old['sources'] if old else {}, module_sources(files, spec))}
    # Dependency invalidation is transitive and independent of task selection.
    again = True
    while again:
        again = False
        for name, spec in cfg['modules'].items():
            if name not in stale and any(d in stale for d in spec['depends_on']):
                stale[name] = {'reasons': ['dependency-stale'], 'changed_sources': []}
                again = True
    summary_path = safe(root, CTX + '/SUMMARY.md')
    summary_stale = (state['summary']['status'] != 'confirmed' or
                     not summary_path.is_file() or
                     digest(summary_path.read_bytes()) != state['summary']['doc_hash'] or
                     state['summary']['sources'] != fingerprints(files))
    covered = set()
    for spec in cfg['modules'].values():
        covered.update(module_sources(files, spec))
    unmapped = sorted(set(files) - covered)
    token = digest({'files': fingerprints(files), 'config': cfg, 'revision': state['revision']})
    return files, metrics, stale, summary_stale, unmapped, token


def select(cfg, task, explicit):
    if explicit:
        selected = explicit.split(',')
        if set(selected) - cfg['modules'].keys():
            raise ValueError('Unknown module selection.')
    else:
        words = set(re.findall(r'[\w-]+', task.lower()))
        ranked = sorted(((len(words & set([name, *spec['keywords']])), name)
                         for name, spec in cfg['modules'].items()), reverse=True)
        selected = [name for score, name in ranked if score][:3]
    # Return dependency names separately; don't automatically load every document.
    return selected


def load(root):
    return config(root), read_json(safe(root, CTX + '/manifest.json'))


@contextlib.contextmanager
def lock(root):
    p = safe(root, CTX + '/.lock')
    try:
        fd = os.open(p, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        raise ValueError('Context is locked. Check active writers before removing .lock.')
    try:
        os.write(fd, str(os.getpid()).encode())
        os.close(fd)
        yield
    finally:
        p.unlink(missing_ok=True)


def log(root, event, revision, modules, details=None):
    # One event per file avoids reading an unbounded journal on resume.
    save(safe(root, f'{CTX}/history/{revision:06d}-{uuid.uuid4().hex[:8]}.json'),
         {'time': now(), 'event': event, 'revision': revision, 'modules': modules,
          'details': details or {}})


def initialize(root, config_file=None):
    folder = safe(root, CTX)
    if folder.exists():
        raise ValueError('Context already exists; resume or rebuild it.')
    cfg = read_json(Path(config_file)) if config_file else read_json(SKILL / 'assets/config.json')
    folder.mkdir()
    save(folder / 'config.json', cfg)
    cfg = config(root)
    with lock(root):
        files, metrics = scan(root, cfg, strict=True)
        summary = (SKILL / 'assets/SUMMARY.md').read_text(encoding='utf-8')
        atomic(folder / 'SUMMARY.md', summary)
        modules = {}
        template = (SKILL / 'assets/module.md').read_text(encoding='utf-8')
        for name, spec in cfg['modules'].items():
            body = template.replace('{{module}}', name)
            atomic(folder / 'modules' / (name + '.md'), body)
            modules[name] = {'status': 'draft', 'sources': module_sources(files, spec),
                             'spec_hash': digest(spec), 'doc_hash': digest(body.encode()), 'updated': now()}
        state = {'schema': 1, 'version': VERSION, 'project_id': uuid.uuid4().hex,
                 'root': str(root), 'revision': 0, 'files': files, 'modules': modules,
                 'summary': {'status': 'draft', 'sources': fingerprints(files),
                             'doc_hash': digest(summary.encode())}, 'last_scan': metrics}
        save(folder / 'manifest.json', state)
        log(root, 'initialize-draft', 0, list(modules))
    return {'initialized': True, 'semantic_context': 'draft; inspect sources and apply a reviewed update',
            'metrics': metrics}


def report(root, mode, task='', explicit='', strict=False):
    cfg, state = load(root)
    files, metrics, stale, summary_stale, unmapped, token = inspect(root, cfg, state, strict)
    selected = select(cfg, task, explicit)
    result = {'project_id': state['project_id'], 'revision': state['revision'], 'scan_token': token,
              'summary_stale': summary_stale, 'stale_modules': stale,
              'unmapped_sources': unmapped[:40], 'unmapped_count': len(unmapped),
              'metrics': metrics, 'selected_modules': selected,
              'read_next': [f'{CTX}/modules/{n}.md' for n in selected],
              'dependencies': {n: cfg['modules'][n]['depends_on'] for n in selected},
              'index': {n: {'level': s['level'], 'keywords': s['keywords']}
                        for n, s in cfg['modules'].items()},
              'valid': not stale and not summary_stale and not unmapped}
    # Bounded lists avoid loading the entire inventory in the model context.
    for row in result['stale_modules'].values():
        row['changed_source_count'] = len(row['changed_sources'])
        row['changed_sources'] = row['changed_sources'][:40]
    if mode != 'validate':
        p = safe(root, CTX + '/SUMMARY.md')
        result['summary'] = checked_text(p.read_text(encoding='utf-8'), 2400) if p.exists() else '(missing)'
    return result


def update(root, payload_file):
    payload = read_json(Path(payload_file))
    with lock(root):
        cfg, state = load(root)
        files, metrics, stale, summary_stale, unmapped, token = inspect(root, cfg, state, strict=True)
        if payload.get('revision') != state['revision'] or payload.get('scan_token') != token:
            raise ValueError('Sources/config/revision changed since review; inspect again.')
        entries = payload.get('modules', {})
        if not isinstance(entries, dict) or set(entries) - cfg['modules'].keys():
            raise ValueError('Invalid update modules.')
        if not entries and 'summary' not in payload:
            raise ValueError('Empty update.')
        prepared = {}
        for name, entry in entries.items():
            body = checked_text(entry['content'], 6000)
            evidence = entry.get('evidence', [])
            current = module_sources(files, cfg['modules'][name])
            if not isinstance(evidence, list) or any(p not in current for p in evidence):
                raise ValueError('Evidence must reference indexed sources mapped to the module.')
            if not evidence and not entry.get('unknown_reason'):
                raise ValueError('Provide source evidence or an explicit unknown_reason.')
            if entry.get('unknown_reason'):
                checked_text(entry['unknown_reason'], 500)
            prepared[name] = (body, evidence, entry.get('unknown_reason'))
        summary = checked_text(payload['summary'], 2400) if 'summary' in payload else None
        note = checked_text(payload.get('note', 'Revisão das fontes e do contexto selecionado.'), 500)
        source_changes = {name: changes(state['modules'].get(name, {}).get('sources', {}),
                                       module_sources(files, cfg['modules'][name])) for name in prepared}
        # All inputs are validated before mutation. Manifest written last; interrupted
        # writes are detected as document drift and require review, never silently trusted.
        for name, (body, evidence, unknown) in prepared.items():
            atomic(safe(root, f'{CTX}/modules/{name}.md'), body)
            state['modules'][name] = {'status': 'confirmed', 'sources': module_sources(files, cfg['modules'][name]),
                                     'spec_hash': digest(cfg['modules'][name]), 'doc_hash': digest(body.encode()),
                                     'evidence': evidence, 'unknown_reason': unknown, 'updated': now()}
        for name in prepared:
            state['modules'][name]['dependency_hashes'] = {
                d: state['modules'].get(d, {}).get('doc_hash') for d in cfg['modules'][name]['depends_on']}
        if summary:
            atomic(safe(root, CTX + '/SUMMARY.md'), summary)
            state['summary'] = {'status': 'confirmed', 'sources': fingerprints(files),
                                'doc_hash': digest(summary.encode()), 'updated': now()}
        state['files'], state['last_scan'] = files, metrics
        state['revision'] += 1
        save(safe(root, CTX + '/manifest.json'), state)
        log(root, 'update', state['revision'], list(entries),
            {'note': note.strip(), 'summary_updated': summary is not None, 'source_changes': source_changes})
    return {'updated_modules': list(entries), 'summary_updated': summary is not None,
            'revision': state['revision'], 'metrics': metrics}


def rebuild(root):
    with lock(root):
        cfg, state = load(root)
        # Preserve content and historical baselines, invalidate trust for semantic review.
        state['summary']['status'] = 'draft'
        for row in state['modules'].values():
            row['status'] = 'draft'
        state['revision'] += 1
        save(safe(root, CTX + '/manifest.json'), state)
        log(root, 'rebuild-invalidated', state['revision'], list(state['modules']))
    return {'rebuild': 'existing content preserved; re-review sources and update all modules'}


def rebind(root):
    with lock(root):
        cfg, state = load(root)
        state['root'] = str(root)
        state['project_id'] = uuid.uuid4().hex
        state['summary']['status'] = 'draft'
        for row in state['modules'].values():
            row['status'] = 'draft'
        state['revision'] += 1
        save(safe(root, CTX + '/manifest.json'), state)
        log(root, 'rebind-invalidated', state['revision'], list(state['modules']))
    return {'rebound': True, 'review_required': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['initialize', 'resume', 'query', 'update', 'validate', 'rebuild', 'rebind'])
    parser.add_argument('--project', required=True, help='Explicit project root, including non-Git projects')
    parser.add_argument('--config', help='Custom module configuration for initialize')
    parser.add_argument('--task', default='')
    parser.add_argument('--modules', default='', help='Comma-separated module ids')
    parser.add_argument('--strict', action='store_true', help='Rehash all eligible sources')
    parser.add_argument('--input', help='Reviewed JSON payload for update')
    args = parser.parse_args()
    try:
        root = Path(args.project).resolve(strict=True)
        if not root.is_dir():
            raise ValueError('Project root is not a directory.')
        if args.mode == 'initialize':
            result = initialize(root, args.config)
        elif args.mode == 'update':
            if not args.input:
                raise ValueError('update requires --input.')
            result = update(root, args.input)
        elif args.mode == 'rebuild':
            result = rebuild(root)
        elif args.mode == 'rebind':
            result = rebind(root)
        else:
            result = report(root, args.mode, args.task, args.modules, args.strict or args.mode == 'validate')
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 2 if args.mode == 'validate' and not result['valid'] else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        # Never echo payloads or source content in diagnostics.
        print(json.dumps({'error': type(exc).__name__, 'message': str(exc) if isinstance(exc, ValueError)
                          and not isinstance(exc, json.JSONDecodeError) else 'Invalid or inaccessible context/input.'}))
        return 1


if __name__ == '__main__':
    sys.exit(main())
