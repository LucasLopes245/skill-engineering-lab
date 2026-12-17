"""Testes de comportamento; todas as sessões invocam processos Python novos."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

LAB = Path(__file__).resolve().parents[2]
SCRIPT = LAB / 'skills/universal/project-context/scripts/context.py'
WORK = LAB / 'work/tests'
WORK.mkdir(parents=True, exist_ok=True)


class ContextTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(dir=WORK)
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(WORK.resolve()), PYTHONDONTWRITEBYTECODE='1')
        self.write('src/orders.py', 'LIMIT = 100\n')
        self.write('docs/api.md', '# API\nConsulta de pedidos.\n')
        self.write('README.md', '# Pedidos\nProjeto sintético.\n')
        self.cfg = {'schema': 1, 'exclude': ['work/*'], 'modules': {
            'orders': {'level': 2, 'keywords': ['pedidos', 'limite'], 'sources': ['src/*'], 'depends_on': []},
            'api': {'level': 3, 'keywords': ['api'], 'sources': ['docs/*'], 'depends_on': ['orders']},
            'overview': {'level': 2, 'keywords': ['objetivo'], 'sources': ['README.md'], 'depends_on': []}}}
        self.write('work/config.json', json.dumps(self.cfg))
        self.call('initialize', '--config', str(self.root / 'work/config.json'))
        self.confirm()

    def write(self, rel, content):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding='utf-8')

    def call(self, mode, *args, expected=0, root=None):
        r = subprocess.run([sys.executable, str(SCRIPT), mode, '--project', str(root or self.root), *args],
                           capture_output=True, text=True, encoding='utf-8', env=self.env)
        self.assertEqual(r.returncode, expected, r.stdout + r.stderr)
        return json.loads(r.stdout)

    def payload(self, names=None, summary=True):
        r = self.call('resume', '--strict')
        evidence = {'orders': ['src/orders.py'], 'api': ['docs/api.md'], 'overview': ['README.md']}
        p = {'revision': r['revision'], 'scan_token': r['scan_token'], 'modules': {
            n: {'content': '# ' + n + '\nConfirmado na fonte: ' + evidence[n][0], 'evidence': evidence[n]}
            for n in (names if names is not None else evidence)}}
        if summary:
            p['summary'] = '# Pedidos\nProjeto sintético de pedidos. Índice: orders, api, overview.\n'
        return p

    def apply(self, p, expected=0):
        self.write('.project-context/pending-update.json', json.dumps(p))
        return self.call('update', '--input', str(self.root / '.project-context/pending-update.json'), expected=expected)

    def confirm(self, names=None, summary=True):
        return self.apply(self.payload(names, summary))

    def test_resume_without_source_reads_and_selective_query(self):
        r = self.call('resume', '--task', 'consultar limite de pedidos')
        self.assertTrue(r['valid'])
        self.assertEqual(r['selected_modules'], ['orders'])
        self.assertEqual(r['metrics']['source_files_hashed'], 0)
        self.assertNotIn('LIMIT', json.dumps(r))
        self.assertEqual(self.call('query', '--modules', 'api')['read_next'], ['.project-context/modules/api.md'])

    def test_partial_update_preserves_other_stale_baselines(self):
        self.write('src/orders.py', 'LIMIT = 200\n')
        self.write('docs/api.md', '# API v2\n')
        self.confirm(['orders'])
        r = self.call('validate', expected=2)
        self.assertNotIn('orders', r['stale_modules'])
        self.assertIn('api', r['stale_modules'])
        self.confirm(['api'])
        self.assertTrue(self.call('validate')['valid'])

    def test_dependency_document_change_survives_upstream_update(self):
        p = self.payload(['orders'])
        p['modules']['orders']['content'] += '\nNova interpretação confirmada.'
        self.apply(p)
        r = self.call('validate', expected=2)
        self.assertIn('dependency-document-changed', r['stale_modules']['api']['reasons'])

    def test_source_deletion_rename_addition_and_unmapped(self):
        (self.root / 'src/orders.py').rename(self.root / 'src/cart.py')
        self.write('new.txt', 'unmapped')
        r = self.call('validate', expected=2)
        self.assertEqual(r['unmapped_sources'], ['new.txt'])
        self.assertEqual(r['stale_modules']['orders']['changed_sources'], ['src/cart.py', 'src/orders.py'])

    def test_strict_detects_same_size_and_preserved_mtime(self):
        p = self.root / 'src/orders.py'
        st = p.stat()
        self.write('src/orders.py', 'LIMIT = 999\n')
        os.utime(p, ns=(st.st_atime_ns, st.st_mtime_ns))
        self.assertIn('orders', self.call('validate', expected=2)['stale_modules'])

    def test_document_edit_and_missing_module(self):
        self.write('.project-context/modules/orders.md', 'Unreviewed change')
        (self.root / '.project-context/modules/api.md').unlink()
        r = self.call('validate', expected=2)
        self.assertIn('document-changed-or-missing', r['stale_modules']['orders']['reasons'])
        self.assertIn('document-changed-or-missing', r['stale_modules']['api']['reasons'])

    def test_stale_revision_and_source_review_token_rejected(self):
        p = self.payload()
        self.confirm()
        self.apply(p, expected=1)
        p = self.payload()
        self.write('src/orders.py', 'LIMIT = 300\n')
        self.apply(p, expected=1)

    def test_excludes_secrets_and_generated_files(self):
        self.write('.env', 'PRIVATE_VALUE=synthetic')
        self.write('node_modules/module.js', 'generated')
        self.write('credentials.json', '{}')
        r = self.call('resume')
        self.assertTrue(r['valid'])
        self.assertEqual(r['metrics']['files_indexed'], 3)

    def test_payload_secret_rejected_before_any_write(self):
        p = self.payload()
        p['modules']['api']['content'] = 'password=' + 'synthetic-test-value'
        before = (self.root / '.project-context/manifest.json').read_bytes()
        result = self.apply(p, expected=1)
        self.assertNotIn('synthetic-test-value', json.dumps(result))
        self.assertEqual(before, (self.root / '.project-context/manifest.json').read_bytes())

    def test_invalid_evidence_and_path_rejected(self):
        p = self.payload(['orders'])
        p['modules']['orders']['evidence'] = ['../outside']
        self.apply(p, expected=1)
        self.call('query', '--modules', '../outside', expected=1)

    def test_moved_project_refused_until_explicit_rebind(self):
        dest = self.root / 'work/copy'
        dest.mkdir()
        shutil.copytree(self.root / '.project-context', dest / '.project-context')
        self.call('resume', root=dest, expected=1)
        self.call('rebind', root=dest)
        self.assertFalse(self.call('validate', root=dest, expected=2)['valid'])

    def test_rebuild_preserves_content_but_invalidates(self):
        before = (self.root / '.project-context/modules/orders.md').read_bytes()
        self.call('rebuild')
        self.assertEqual(before, (self.root / '.project-context/modules/orders.md').read_bytes())
        self.assertEqual(len(self.call('validate', expected=2)['stale_modules']), 3)

    def test_context_lock_refuses_concurrent_writer(self):
        p = self.payload()
        self.write('.project-context/.lock', 'synthetic-lock')
        self.apply(p, expected=1)

    def test_config_change_invalidates_mapping(self):
        self.cfg['modules']['orders']['sources'].append('other/*')
        self.write('.project-context/config.json', json.dumps(self.cfg))
        self.assertIn('mapping-changed', self.call('validate', expected=2)['stale_modules']['orders']['reasons'])

    def test_git_staged_untracked_and_committed_changes(self):
        def git(*args):
            subprocess.run(['git', '-C', str(self.root), *args], check=True, capture_output=True, env=self.env)
        git('init', '-b', 'main')
        self.write('.gitignore', '.project-context/\nwork/\n')
        self.cfg['modules']['overview']['sources'].append('.gitignore')
        self.write('.project-context/config.json', json.dumps(self.cfg))
        git('add', 'src', 'docs', 'README.md', '.gitignore')
        git('-c', 'user.name=Skill Lab Test', '-c', 'user.email=test@example.invalid', 'commit', '-m', 'fixture')
        self.confirm()
        self.assertEqual(self.call('resume')['metrics']['source_files_hashed'], 0)
        self.write('src/orders.py', 'LIMIT = 250\n')
        git('add', 'src/orders.py')
        r = self.call('resume')
        self.assertIn('orders', r['stale_modules'])
        self.assertEqual(r['metrics']['backend'], 'git+sha256')
        git('-c', 'user.name=Skill Lab Test', '-c', 'user.email=test@example.invalid', 'commit', '-m', 'change')
        self.write('src/new.py', 'NEW = True\n')
        self.assertEqual(self.call('validate', expected=2)['stale_modules']['orders']['changed_source_count'], 2)

    def test_no_git_backend(self):
        self.assertEqual(self.call('resume')['metrics']['backend'], 'filesystem+sha256')

    def test_context_symlink_refused(self):
        target = self.root / 'work/outside.md'
        target.write_text('outside', encoding='utf-8')
        p = self.root / '.project-context/modules/orders.md'
        p.unlink()
        try:
            p.symlink_to(target)
        except OSError:
            self.skipTest('OS does not permit symlinks')
        self.call('resume', expected=1)

    def test_summary_drift_and_size_budget(self):
        self.write('src/orders.py', 'LIMIT = 500\n')
        self.confirm(['orders'], summary=False)
        self.assertTrue(self.call('resume')['summary_stale'])
        p = self.payload()
        p['summary'] = 'x' * 2401
        self.apply(p, expected=1)

    def test_initialize_starts_draft_and_refuses_overwrite(self):
        dest = self.root / 'work/new-project'
        dest.mkdir()
        self.call('initialize', root=dest)
        r = self.call('validate', root=dest, expected=2)
        self.assertTrue(r['summary_stale'])
        self.assertTrue(all('draft' in m['reasons'] for m in r['stale_modules'].values()))
        self.call('initialize', root=dest, expected=1)

    def test_installer_is_idempotent_and_preserves_divergent_copy(self):
        installer = LAB / 'tools/install_project_context.py'
        def run(expected):
            r = subprocess.run([sys.executable, str(installer), '--project', str(self.root)],
                               capture_output=True, env=self.env)
            self.assertEqual(r.returncode, expected, r.stdout + r.stderr)
        run(0)
        run(0)
        target = self.root / '.agents/skills/project-context/SKILL.md'
        target.write_text('local change', encoding='utf-8')
        run(1)
        self.assertEqual(target.read_text(encoding='utf-8'), 'local change')


if __name__ == '__main__':
    unittest.main(verbosity=2)
