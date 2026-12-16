import { test } from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, mkdirSync, writeFileSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { build, makeZip, readZip } from './build_packages.mjs';

function fixture(extra = {}) {
  const root = mkdtempSync(join(tmpdir(), 'skills-'));
  const dir = join(root, 'skills/universal/exemplo');
  mkdirSync(dir, { recursive: true });
  writeFileSync(join(dir, 'SKILL.md'), '---\nname: exemplo\ndescription: Skill sintética.\n---\nCorpo.\n');
  const skill = {
    name: 'exemplo', path: 'skills/universal/exemplo', title: 'Exemplo', category: 'c', version: '1.0.0', type: 'own',
    summary: 's', when: 'w', author: 'a', license: 'MIT', source: 'https://example.com', dependencies: 'd',
    validation: 'v', example: 'e', distribute: true, ...extra,
  };
  writeFileSync(join(root, 'skills/catalog.json'), JSON.stringify({ categories: { c: { title: 'C' } }, skills: [skill] }));
  for (const d of ['README.md', 'CATALOG.md']) writeFileSync(join(root, d), '<!-- catalogo:inicio -->\n<!-- catalogo:fim -->\n');
  return { root, dir };
}

test('ZIP é determinístico e íntegro', () => {
  const files = new Map([['a/b.md', Buffer.from('olá')], ['a/SKILL.md', Buffer.from('x')]]);
  assert.deepEqual(makeZip(files), makeZip(new Map([...files].reverse())));
  assert.equal(readZip(makeZip(files)).get('a/b.md').toString(), 'olá');
});

test('gera pacote com pasta raiz e passa no --check', () => {
  const { root } = fixture();
  assert.deepEqual(build(root).errors, []);
  const zip = readZip(readFileSync(join(root, 'packages/c/exemplo-v1.0.0.zip')));
  assert.ok(zip.has('exemplo/SKILL.md'));
  assert.deepEqual(build(root, 'check').errors, []);
  rmSync(root, { recursive: true });
});

test('conteúdo alterado sem nova versão é recusado', () => {
  const { root, dir } = fixture();
  build(root);
  writeFileSync(join(dir, 'novo.md'), 'mudança');
  assert.match(build(root).errors.join(), /sem mudar a versão/);
  rmSync(root, { recursive: true });
});

test('segredo ou tipo proibido bloqueia a publicação', () => {
  const { root, dir } = fixture();
  writeFileSync(join(dir, 'x.md'), 'chave: AKIA' + 'ABCDEFGHIJKLMNOP');
  writeFileSync(join(dir, 'x.exe'), 'bin');
  const errors = build(root).errors.join();
  assert.match(errors, /chave AWS/);
  assert.match(errors, /tipo de arquivo/);
  rmSync(root, { recursive: true });
});

test('distribute=false não gera pacote; terceiros exigem LICENSE', () => {
  const off = fixture({ distribute: false });
  build(off.root);
  assert.throws(() => readFileSync(join(off.root, 'packages/c/exemplo-v1.0.0.zip')));
  const ext = fixture({ type: 'external' });
  assert.match(build(ext.root).errors.join(), /LICENSE/);
});
