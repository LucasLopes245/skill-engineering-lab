---
name: power-automate-ms-referencia
description: Referência do plugin Power Automate da Microsoft: criar, depurar e gerenciar fluxos, definições WDL, conexões e erros. Sem o servidor FlowAgent.
license: MIT
---

# Power Automate (Microsoft) — referência

**Tipo:** Adaptação (referência documental). Camada de conhecimento extraída de material público da Microsoft; **não é** a ferramenta original.
**Fonte:** microsoft/power-platform-skills (plugin power-automate) (commit `740b196`). **Licença:** MIT. Texto original preservado em `references/`; ver `NOTICE.md`.

## Como usar
- Use os arquivos em `references/` como **conhecimento de apoio**: consulte o índice abaixo, abra apenas o arquivo pertinente e responda com base nele.
- Os textos originais foram escritos para um agente com ferramentas (MCP, CLI, scripts). **Neste ambiente essas ferramentas não existem.** Ao encontrar instruções para executar comandos, chamar ferramentas MCP, autenticar ou publicar, trate-as como descrição do procedimento: explique ao usuário o que seria feito e quem deve executar. Nunca afirme que algo foi executado, publicado, conectado ou testado.
- Não invente dados de ambiente, IDs, URLs ou resultados. Peça ao usuário o que faltar.

## Disponível
Procedimentos de construção e diagnóstico de fluxos, referência de definição, padrões de conexão, solução de erros e CLI.

## Indisponível neste pacote
Servidor MCP FlowAgent (listar, criar, publicar, executar e excluir fluxos), autenticação e qualquer acesso a ambientes. Em conflito com padrões internos da equipe, prevalecem os padrões internos.

## Índice de referências
- `references/build-flow/skill.md` — Autonomously build a complete Power Automate flow from a description. Use when you need to generate a full flow definition and create it.
- `references/create-flow/skill.md` — Guided flow creation wizard. Use when the user wants to create a new flow interactively.
- `references/debug-flow/skill.md` — Debug a failed Power Automate flow run. Use when a flow failed, has errors, or the user wants to troubleshoot a run.
- `references/diagnose-flow/skill.md` — Deep autonomous diagnosis of a failed flow run. Provide environment, flow, and run IDs. Use when the user asks to diagnose or deeply investigate a specific failed flow ru…
- `references/manage-flows/skill.md` — Manage flow lifecycle - publish, test, batch operations, inventory reports. Use when the user asks to publish, test, batch manage, or get an inventory of flows.
- `references/browse-flows/skill.md` — Browse Power Automate environments and flows interactively. Use when the user wants to browse, list, or explore their flows and environments.
- `references/manage-desktop-flows/skill.md` — Manage and run Power Automate Desktop (RPA) flows and machine groups. Use when the user asks about desktop flows, RPA, or machine groups.
- `references/geral/` — material de apoio (ver pasta)
