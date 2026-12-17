# Skill Engineering Lab

Este repositório pesquisa, desenvolve, avalia e distribui o menor conjunto de skills que produza benefício demonstrável. Escreva documentação em português brasileiro e identificadores técnicos em inglês.

- Preserve intenção e escopo do usuário. Antes de criar uma skill, registre necessidade, recorrência, abrangência, sobreposição e benefício esperado no `CATALOG.md`.
- Prefira modularidade, reutilização, adaptabilidade, segurança, economia de contexto, separação de responsabilidades, manutenção, confiabilidade, evidência, simplicidade e compatibilidade com Agent Skills e Codex.
- Use `skills/` como biblioteca versionada; `.agents/skills/` somente para skills que auxiliam este laboratório. Não instale globalmente sem seleção e homologação.
- Leia apenas o documento necessário: arquitetura em `docs/architecture.md`, processo em `docs/development-standards.md`, avaliação em `docs/evaluation-standards.md`, distribuição em `docs/installation-guide.md` e decisões em `docs/governance.md`.
- Diferencie proposta, teste executado e resultado comprovado. Registre fontes em `research/sources.md`, resultados em `evaluations/results/` e mudanças em `CHANGELOG.md`.
- Valide antes de distribuir: `node tools/skill_lab.mjs validate`; revise conteúdo e riscos manualmente. Não versione segredos, dados pessoais ou conteúdo corporativo.
- Para publicar, registre a skill em `skills/catalog.json` e rode `node tools/build_packages.mjs`. Não edite `packages/` à mão. Detalhes em `docs/packaging.md`.

## Skill Lab: contexto e validação

- `project-context` fica em `skills/universal/project-context`; a instalação local
  em `.agents/skills/project-context` é uma cópia de avaliação, ignorada pelo Git.
- Se o projeto em trabalho já tiver `.project-context`, use `resume` com a raiz e
  a tarefa; leia apenas módulos relevantes. Inicialize quando solicitado ou necessário
  à continuidade. Não inicialize automaticamente o contexto de todo o laboratório
  para testar uma fixture.
- Ao concluir mudanças relevantes em projeto com contexto, atualize módulos
  afetados e valide. Se algo continuar desatualizado, declare a lacuna.
- Ao alterar esta skill: `python evaluations/test-cases/test_project_context.py`
  e `python tools/demo_project_context.py`, além dos validadores existentes.
- Veja `docs/skill-lab.md` para instalação, arquitetura, modos e limites.
