# Fontes e força da evidência

Consultadas em 2026-12-10:

| Fonte | Tipo | Uso |
| --- | --- | --- |
| [Agent Skills specification](https://agentskills.io/specification) | Especificação | Estrutura e frontmatter obrigatórios. |
| [OpenAI: Build skills](https://developers.openai.com/plugins/build/skills) | Oficial | Skill como fluxo reutilizável; skill creator. |
| [OpenAI: Skills concepts](https://developers.openai.com/plugins/concepts/skills) | Oficial | Limite entre skill e MCP. |
| [OpenAI skills](https://github.com/openai/skills) | Repositório oficial | Exemplos; não copiados para este projeto. |
| [OpenAI Codex](https://github.com/openai/codex) | Repositório oficial | Referência do produto. |
| [OpenAI CLI installation](https://developers.openai.com/api/reference/cli) | Oficial | Diretórios `.agents/skills/` e `~/.agents/skills/` para Codex. |
| [GitHub CLI auth login](https://cli.github.com/manual/gh_auth_login) | Oficial | Login por navegador. |

Fontes para leitura crítica posterior, sem alegar validação nesta etapa: [Skills and Agents SDK](https://developers.openai.com/blog/skills-agents-sdk), [Eval skills](https://developers.openai.com/blog/eval-skills), [artigo arXiv 2602.12670](https://arxiv.org/abs/2602.12670), [vídeo indicado](https://www.youtube.com/watch?v=n8crERXHHLw). Experiências comunitárias serão registradas somente com fonte, data e contexto. Recomendações de comunidade não substituem especificação ou testes locais.

## Project Context — consulta em 17/12/2026

- https://learn.chatgpt.com/docs/build-skills — formato, carregamento progressivo, descoberta em .agents/skills e seleção explícita.
- https://learn.chatgpt.com/docs/agent-configuration/agents-md — instruções persistentes por projeto.
- https://learn.chatgpt.com/docs/hooks — eventos, confiança, limites por superfície e timeout de SessionEnd.
- Evidência local: codex-cli 0.178.0-alpha.5, Python 3.14.3, Git 2.53.0; testes e limitações em evaluations/results/project-context.md.
