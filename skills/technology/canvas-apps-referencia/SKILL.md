---
name: canvas-apps-referencia
description: Referência Power Apps Canvas: planejamento, guia de design e técnico, verificações de qualidade e fontes de dados. Sem o servidor Canvas Authoring.
license: MIT
---

# Canvas Apps (Microsoft) — referência

**Tipo:** Adaptação (referência documental). Camada de conhecimento extraída de material público da Microsoft; **não é** a ferramenta original.
**Fonte:** microsoft/power-platform-skills (plugin canvas-apps) (commit `740b196`). **Licença:** MIT. Texto original preservado em `references/`; ver `NOTICE.md`.

## Como usar
- Use os arquivos em `references/` como **conhecimento de apoio**: consulte o índice abaixo, abra apenas o arquivo pertinente e responda com base nele.
- Os textos originais foram escritos para um agente com ferramentas (MCP, CLI, scripts). **Neste ambiente essas ferramentas não existem.** Ao encontrar instruções para executar comandos, chamar ferramentas MCP, autenticar ou publicar, trate-as como descrição do procedimento: explique ao usuário o que seria feito e quem deve executar. Nunca afirme que algo foi executado, publicado, conectado ou testado.
- Não invente dados de ambiente, IDs, URLs ou resultados. Peça ao usuário o que faltar.

## Disponível
Guias de design e técnicos, modelos de plano, verificações de QA e procedimento de criação/edição de apps em YAML (.pa.yaml).

## Indisponível neste pacote
Servidor MCP canvas-authoring (sessão de coautoria, compilação, sincronização), Power Apps Studio e subagentes. Não há como compilar ou abrir apps aqui.

## Índice de referências
- `references/canvas-app/skill.md` — Creates or edits a Power Apps Canvas App through the Canvas Authoring MCP coauthoring session. Handles new app generation from requirements, simple inline edits, and comp…
- `references/add-data-source/skill.md` — Guide the user to add a data source, connection, or API connector to a Canvas App via Power Apps Studio, then verify and continue. USE WHEN the user asks to add a data so…
- `references/geral/` — material de apoio (ver pasta)
