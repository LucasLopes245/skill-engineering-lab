import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { resolve, join, basename, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const categories = ['universal', 'technology', 'domain', 'meta'];
function validate(folder) {
  const file = join(folder, 'SKILL.md');
  if (!existsSync(file)) return [`${folder}: SKILL.md ausente`];
  const content = readFileSync(file, 'utf8').replace(/^\uFEFF/, '');
  const match = content.match(/^---\s*\r?\n([\s\S]*?)\r?\n---\s*\r?\n([\s\S]*)$/);
  if (!match) return [`${file}: frontmatter YAML e corpo obrigatórios`];
  const fields = Object.fromEntries([...match[1].matchAll(/^([a-z][a-z-]*):\s*(.*?)\s*$/gm)].map(m => [m[1], m[2].replace(/^['"]|['"]$/g, '')]));
  const errors = [];
  if (!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(fields.name ?? '') || fields.name.length > 64 || fields.name !== basename(folder)) errors.push(`${file}: name inválido ou diferente da pasta`);
  if (!fields.description || fields.description.length > 1024) errors.push(`${file}: description ausente ou longa demais`);
  if (!match[2].trim()) errors.push(`${file}: corpo vazio`);
  if (content.includes('<nome>') || content.includes('Descreva a capacidade')) errors.push(`${file}: placeholder de template`);
  return errors;
}
const arg = process.argv[2];
if (process.argv.length > 3 || (arg && arg !== 'validate' && (!existsSync(arg) || !statSync(arg).isDirectory()))) {
  console.error('Uso: node tools/skill_lab.mjs [validate|<diretorio-da-skill>]');
  process.exit(2);
}
const folders = arg && arg !== 'validate' ? [resolve(arg)] : [
  ...categories.flatMap(c => readdirSync(join(root, 'skills', c), { withFileTypes: true }).filter(e => e.isDirectory()).map(e => join(root, 'skills', c, e.name))),
  ...readdirSync(join(root, '.agents', 'skills'), { withFileTypes: true }).filter(e => e.isDirectory()).map(e => join(root, '.agents', 'skills', e.name)),
];
const errors = folders.flatMap(validate);
for (const error of errors) console.error(error);
console.log(`Skills verificadas: ${folders.length}; erros: ${errors.length}`);
process.exit(errors.length ? 1 : 0);
