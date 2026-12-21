#!/usr/bin/env node
// Gera os ZIPs de distribuição e o catálogo a partir de skills/catalog.json.
// Uso: node tools/build_packages.mjs          gera/atualiza packages/, README.md e CATALOG.md
//      node tools/build_packages.mjs --check  falha se algo estiver desatualizado (não escreve)
//      node tools/build_packages.mjs --lint   só valida as fontes (não escreve)
import { createHash } from 'node:crypto';
import { existsSync, mkdirSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { inflateRawSync } from 'node:zlib';

const REPO = 'LucasLopes245/skill-engineering-lab';
const ALLOWED_EXT = new Set(['md', 'json', 'yml', 'yaml', 'py', 'txt', 'csv', 'html', 'ps1', 'docx']);
const ALLOWED_BARE = new Set(['LICENSE']);
const SECRETS = [
  [/ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}/, 'token do GitHub'],
  [/\bsk-[A-Za-z0-9_-]{32,}/, 'chave de API'],
  [/\bAKIA[0-9A-Z]{16}\b/, 'chave AWS'],
  [/\beyJ[A-Za-z0-9_-]{20,}\.eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}/, 'JWT'],
  [/-----BEGIN [A-Z ]*PRIVATE KEY-----/, 'chave privada'],
  [/AccountKey=[A-Za-z0-9+/]{40,}|SharedAccessSignature=sv=/, 'string de conexão'],
];

const CRC = Array.from({ length: 256 }, (_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});
export function crc32(buf) {
  let c = 0xffffffff;
  for (const b of buf) c = CRC[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
}

// ZIP sem compressão e com data fixa: o resultado é idêntico em qualquer máquina.
export function makeZip(files) {
  const local = [], central = [];
  let offset = 0;
  for (const [name, data] of [...files].sort((a, b) => (a[0] < b[0] ? -1 : 1))) {
    const n = Buffer.from(name, 'utf8');
    const crc = crc32(data);
    const head = Buffer.alloc(30);
    head.writeUInt32LE(0x04034b50, 0); head.writeUInt16LE(20, 4); head.writeUInt16LE(0x800, 6);
    head.writeUInt16LE(0x21, 12); head.writeUInt32LE(crc, 14);
    head.writeUInt32LE(data.length, 18); head.writeUInt32LE(data.length, 22); head.writeUInt16LE(n.length, 26);
    const cd = Buffer.alloc(46);
    cd.writeUInt32LE(0x02014b50, 0); cd.writeUInt16LE(20, 4); cd.writeUInt16LE(20, 6); cd.writeUInt16LE(0x800, 8);
    cd.writeUInt16LE(0x21, 14); cd.writeUInt32LE(crc, 16);
    cd.writeUInt32LE(data.length, 20); cd.writeUInt32LE(data.length, 24); cd.writeUInt16LE(n.length, 28);
    cd.writeUInt32LE(offset, 42);
    local.push(head, n, data);
    central.push(cd, n);
    offset += 30 + n.length + data.length;
  }
  const size = central.reduce((s, b) => s + b.length, 0);
  const end = Buffer.alloc(22);
  end.writeUInt32LE(0x06054b50, 0);
  end.writeUInt16LE(files.size, 8); end.writeUInt16LE(files.size, 10);
  end.writeUInt32LE(size, 12); end.writeUInt32LE(offset, 16);
  return Buffer.concat([...local, ...central, end]);
}

export function readZip(buf) {
  const files = new Map();
  const end = buf.lastIndexOf(Buffer.from([0x50, 0x4b, 0x05, 0x06]));
  let p = buf.readUInt32LE(end + 16);
  for (let i = 0; i < buf.readUInt16LE(end + 10); i++) {
    const method = buf.readUInt16LE(p + 10), size = buf.readUInt32LE(p + 20), nlen = buf.readUInt16LE(p + 28);
    const at = buf.readUInt32LE(p + 42);
    const name = buf.toString('utf8', p + 46, p + 46 + nlen);
    const start = at + 30 + buf.readUInt16LE(at + 26) + buf.readUInt16LE(at + 28);
    const raw = buf.subarray(start, start + size);
    const data = method === 8 ? inflateRawSync(raw) : raw;
    if (crc32(data) !== buf.readUInt32LE(p + 16)) throw new Error(`CRC inválido: ${name}`);
    files.set(name, data);
    p += 46 + nlen + buf.readUInt16LE(p + 30) + buf.readUInt16LE(p + 32);
  }
  return files;
}

function walk(dir, prefix = '') {
  const out = [];
  for (const e of readdirSync(dir, { withFileTypes: true })) {
    if (e.name === '__pycache__') continue;
    const rel = prefix ? `${prefix}/${e.name}` : e.name;
    if (e.isSymbolicLink()) throw new Error(`Link simbólico não permitido: ${rel}`);
    if (e.isDirectory()) out.push(...walk(join(dir, e.name), rel));
    else out.push(rel);
  }
  return out;
}

export function lintSkill(root, s, categories) {
  const errors = [];
  const fail = m => errors.push(`${s.name}: ${m}`);
  if (!categories[s.category]) fail(`categoria desconhecida "${s.category}"`);
  if (!/^\d+\.\d+\.\d+$/.test(s.version ?? '')) fail('versão deve seguir X.Y.Z');
  for (const k of ['title', 'summary', 'when', 'author', 'license', 'source', 'dependencies', 'validation', 'example', 'type'])
    if (!s[k]) fail(`campo "${k}" ausente em skills/catalog.json`);
  const dir = join(root, s.path);
  if (!existsSync(join(dir, 'SKILL.md'))) { fail('SKILL.md ausente'); return { errors, files: new Map() }; }
  const skill = readFileSync(join(dir, 'SKILL.md'), 'utf8');
  if (!new RegExp(`^name:\\s*${s.name}\\s*$`, 'm').test(skill)) fail('name do SKILL.md difere do catálogo');
  if (s.type !== 'own' && !existsSync(join(dir, 'LICENSE'))) fail('conteúdo de terceiros exige arquivo LICENSE');
  const files = new Map();
  for (const rel of walk(dir)) {
    const base = rel.split('/').pop();
    const ext = base.includes('.') ? base.split('.').pop().toLowerCase() : '';
    if (ext ? !ALLOWED_EXT.has(ext) : !ALLOWED_BARE.has(base)) fail(`tipo de arquivo não permitido: ${rel}`);
    const data = readFileSync(join(dir, rel));
    const text = data.toString('utf8');
    for (const [re, label] of SECRETS) if (re.test(text)) fail(`possível ${label} em ${rel}`);
    files.set(`${s.name}/${rel}`, data);
  }
  return { errors, files };
}

const zipPath = s => `packages/${s.category}/${s.name}-v${s.version}.zip`;

export function renderTable(catalog) {
  const raw = `https://github.com/${REPO}/raw/main`;
  const out = [];
  const mark = { testada: '✅', instalada: '🟢', formato: '⚪', risco: '⚠️', nao: '—' };
  const ais = ['ChatGPT', 'Claude', 'Claude Code', 'Codex', 'Copilot Studio'];
  out.push('### Funciona na minha IA?', '',
    '✅ carregada e testada · 🟢 instalada, uso não testado · ⚪ formato compatível, não testado · ⚠️ pode ser recusada (veja os detalhes)', '',
    `| Competência | ${ais.join(' | ')} |`, `| --- |${ais.map(() => ' :---: |').join('')}`);
  for (const s of catalog.skills.filter(x => x.distribute))
    out.push(`| ${s.title} | ${ais.map(a => mark[s.compat?.[a] ?? 'nao']).join(' | ')} |`);
  out.push('');
  for (const [key, cat] of Object.entries(catalog.categories)) {
    const skills = catalog.skills.filter(s => s.category === key && s.distribute);
    if (!skills.length) continue;
    out.push(`### ${cat.title}`, '', '| Competência | Para que serve | Quando usar | Versão | Baixar |', '| --- | --- | --- | --- | --- |');
    for (const s of skills)
      out.push(`| [${s.title}](${s.path}/SKILL.md) | ${s.summary} | ${s.when} | ${s.version} | **[⬇ ZIP](${raw}/${zipPath(s)})** |`);
    out.push('');
    for (const s of skills) {
      const type = { own: 'Própria da equipe', external: 'Externa', adaptation: 'Adaptação (referência documental)' }[s.type];
      out.push('<details>', `<summary>Detalhes: ${s.title}</summary>`, '',
        `- **Tipo:** ${type}`,
        `- **Autoria e licença:** ${s.author}, ${s.license} ([fonte oficial](${s.source}))`,
        `- **Dependências:** ${s.dependencies}`,
        `- **Validação:** ${s.validation}`,
        `- **Exemplo de pedido:** “${s.example}”`,
        `- **Arquivos-fonte:** [${s.path}](${s.path})`,
        ...(s.claudeWebNote ? [`- **Atenção (Claude):** ${s.claudeWebNote}`] : []),
        '', '</details>', '');
    }
  }
  return out.join('\n');
}

export function inject(doc, body) {
  const re = /(<!-- catalogo:inicio -->)[\s\S]*?(<!-- catalogo:fim -->)/;
  if (!re.test(doc)) throw new Error('Marcadores <!-- catalogo:inicio/fim --> ausentes');
  return doc.replace(re, (_, a, b) => `${a}\n\n${body}\n${b}`);
}

export function build(root, mode = 'write') {
  const catalog = JSON.parse(readFileSync(join(root, 'skills/catalog.json'), 'utf8'));
  const errors = [], outputs = new Map(), sums = [];
  const registered = new Set(catalog.skills.map(s => s.path));
  for (const c of ['universal', 'technology', 'domain', 'meta']) {
    const base = join(root, 'skills', c);
    if (!existsSync(base)) continue;
    for (const e of readdirSync(base, { withFileTypes: true }))
      if (e.isDirectory() && !registered.has(`skills/${c}/${e.name}`)) errors.push(`skills/${c}/${e.name}: não registrada em skills/catalog.json`);
  }
  for (const s of catalog.skills) {
    const r = lintSkill(root, s, catalog.categories);
    errors.push(...r.errors);
    if (!s.distribute || r.errors.length) continue;
    const rel = zipPath(s), file = join(root, rel);
    let zip = makeZip(r.files);
    if (existsSync(file)) {
      const old = readFileSync(file), prev = readZip(old);
      const same = prev.size === r.files.size && [...r.files].every(([k, v]) => prev.get(k)?.equals(v));
      if (!same) errors.push(`${s.name}: conteúdo mudou sem mudar a versão ${s.version}; incremente "version" em skills/catalog.json`);
      else zip = old;
    } else if (mode === 'check') errors.push(`${rel} não foi gerado`);
    outputs.set(rel, zip);
    sums.push(`${createHash('sha256').update(zip).digest('hex')}  ${rel.replace('packages/', '')}`);
  }
  if (errors.length || mode === 'lint') return { errors, written: [] };

  outputs.set('packages/SHA256SUMS.txt', Buffer.from(sums.sort((a, b) => (a.slice(66) < b.slice(66) ? -1 : 1)).join('\n') + '\n'));
  const table = renderTable(catalog);
  for (const doc of ['README.md', 'CATALOG.md']) {
    const cur = readFileSync(join(root, doc), 'utf8').replace(/\r\n/g, '\n');
    outputs.set(doc, Buffer.from(inject(cur, table)));
  }

  const written = [];
  const stale = existsSync(join(root, 'packages'))
    ? walk(join(root, 'packages')).map(f => `packages/${f}`).filter(f => f.endsWith('.zip') && !outputs.has(f)) : [];
  for (const [rel, data] of outputs) {
    const file = join(root, rel);
    const cur = existsSync(file) ? readFileSync(file) : null;
    const eq = cur && (rel.endsWith('.zip') ? cur.equals(data) : cur.toString('utf8').replace(/\r\n/g, '\n') === data.toString('utf8'));
    if (eq) continue;
    written.push(rel);
    if (mode === 'write') { mkdirSync(dirname(file), { recursive: true }); writeFileSync(file, data); }
  }
  for (const rel of stale) { written.push(`${rel} (removido)`); if (mode === 'write') rmSync(join(root, rel)); }
  if (mode === 'check' && written.length) errors.push(`Desatualizado (rode node tools/build_packages.mjs): ${written.join(', ')}`);
  return { errors, written };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const mode = process.argv.includes('--check') ? 'check' : process.argv.includes('--lint') ? 'lint' : 'write';
  const { errors, written } = build(resolve(dirname(fileURLToPath(import.meta.url)), '..'), mode);
  for (const e of errors) console.error(`ERRO ${e}`);
  if (mode === 'write') for (const f of written) console.log(`atualizado: ${f}`);
  console.log(`Empacotamento (${mode}): ${errors.length} erro(s)`);
  process.exit(errors.length ? 1 : 0);
}
