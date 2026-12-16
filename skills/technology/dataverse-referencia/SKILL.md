---
name: dataverse-referencia
description: Referência Dataverse: consultas, dados, metadados, soluções, segurança e administração. Conhecimento apenas; sem MCP, CLI ou acesso a ambientes.
license: MIT
---

# Dataverse — referência

**Tipo:** Adaptação (referência documental). Camada de conhecimento extraída de material público da Microsoft; **não é** a ferramenta original.
**Fonte:** microsoft/Dataverse-skills (commit `d4c596a`). **Licença:** MIT. Texto original preservado em `references/`; ver `NOTICE.md`.

## Como usar
- Use os arquivos em `references/` como **conhecimento de apoio**: consulte o índice abaixo, abra apenas o arquivo pertinente e responda com base nele.
- Os textos originais foram escritos para um agente com ferramentas (MCP, CLI, scripts). **Neste ambiente essas ferramentas não existem.** Ao encontrar instruções para executar comandos, chamar ferramentas MCP, autenticar ou publicar, trate-as como descrição do procedimento: explique ao usuário o que seria feito e quem deve executar. Nunca afirme que algo foi executado, publicado, conectado ou testado.
- Não invente dados de ambiente, IDs, URLs ou resultados. Peça ao usuário o que faltar.

## Disponível
Regras, modelos de consulta OData/Web API, modelagem de dados, ciclo de vida de soluções, segurança e administração.

## Indisponível neste pacote
Servidor MCP do Dataverse, Dataverse CLI, Python SDK, PAC CLI, autenticação, scripts (`auth.py`), `dv-connect`, `erp-sql`, `erp-xpp`. Nada disso roda no ChatGPT. Pacotes de Finance and Operations e acesso SQL foram deixados de fora.

## Índice de referências
- `references/dv-overview/skill.md` — Foundational cross-cutting context for Dataverse / Power Platform work — scope and the skill map, the tool-capability reference, the safety rules, and the safe change lif…
- `references/dv-query/skill.md` — Bulk reads, multi-page iteration, and analytics over Dataverse data. Use when the user wants to read, list, filter, aggregate, group, join, or analyze records — including…
- `references/dv-data/skill.md` — Record-level CRUD and bulk operations — create, update, delete, upsert, CSV import, multi-table foreign-key loads, AI-generated sample data. Use when the user wants to wr…
- `references/dv-metadata/skill.md` — Dataverse schema authoring and inspection — tables, columns, relationships, forms, and views. Use when the user wants to define, evolve, or inspect the data model — add a…
- `references/dv-solution/skill.md` — Dataverse solution lifecycle — create, export, import, promote across environments, and validate deployments. Use when the user wants to package customizations, deploy to…
- `references/dv-security/skill.md` — Security-role assignment, user access, application users, business units, and admin self-elevation in Dataverse environments. Use when the user wants to give someone acce…
- `references/dv-admin/skill.md` — Environment-level Dataverse administration — bulk delete, retention/archival, organization settings, OrgDB settings, recycle bin, audit, and the 37 allowlisted PPAC toggl…
