# Skill Engineering Lab

Laboratório de pesquisa, desenvolvimento, avaliação e distribuição seletiva de Agent Skills para Codex. A biblioteca versionada está em `skills/`; as skills usadas pelo próprio projeto ficam em `.agents/skills/`. Nenhuma skill está homologada ou instalada nesta fundação.

## Comece aqui

1. Leia `AGENTS.md`, `CATALOG.md` e `docs/roadmap.md`.
2. Consulte `docs/architecture.md` para responsabilidades e `docs/development-standards.md` para o ciclo de desenvolvimento.
3. Crie uma candidata somente após justificar a necessidade no catálogo. Use `templates/skill-proposal.md` e `templates/SKILL.md`.
4. Execute `node tools/skill_lab.mjs validate` (Node.js 18+; sem pacotes externos). Avalie conforme `docs/evaluation-standards.md`.

## Outro computador

Instale Git, Node.js 18+ e Codex. Após autenticar o GitHub por mecanismo oficial, execute `git clone https://github.com/LucasLopes245/skill-engineering-lab.git`, entre na pasta e abra a pasta no Codex. Leia os três documentos acima para retomar o contexto. Use `git pull --ff-only` antes de trabalhar; após validação, faça commits descritivos e `git push origin main`. A instalação seletiva de skills homologadas está em `docs/installation-guide.md`.

O projeto não depende de pacotes Node.js externos. O GitHub CLI é necessário apenas para operações de criação/autenticação do repositório. Consulte o remote com `git remote -v` para confirmar a origem após a publicação.
