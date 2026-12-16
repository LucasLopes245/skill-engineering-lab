---
name: copilot-studio-workflow-referencia
description: Fluxo de desenvolvimento de agentes Copilot Studio em YAML: pull, revert, push, publish, empacotamento de soluções e armadilhas conhecidas. Sem scripts.
license: MIT
---

# Copilot Studio Workflow (FastTrack) — referência

**Tipo:** Adaptação (referência documental). Camada de conhecimento extraída de material público da Microsoft; **não é** a ferramenta original.
**Fonte:** microsoft/FastTrack (copilot-studio-workflow) (commit `542095c`). **Licença:** MIT. Texto original preservado em `references/`; ver `NOTICE.md`.

## Como usar
- Use os arquivos em `references/` como **conhecimento de apoio**: consulte o índice abaixo, abra apenas o arquivo pertinente e responda com base nele.
- Os textos originais foram escritos para um agente com ferramentas (MCP, CLI, scripts). **Neste ambiente essas ferramentas não existem.** Ao encontrar instruções para executar comandos, chamar ferramentas MCP, autenticar ou publicar, trate-as como descrição do procedimento: explique ao usuário o que seria feito e quem deve executar. Nunca afirme que algo foi executado, publicado, conectado ou testado.
- Não invente dados de ambiente, IDs, URLs ou resultados. Peça ao usuário o que faltar.

## Disponível
Ciclo pull→revert→edit→push→publish→test, regras de empacotamento com pac, armadilhas da plataforma e guia de fluxo de trabalho.

## Indisponível neste pacote
Scripts PowerShell (`cps-status`, `cps-preflight`, `cps-revert`, `cps-add-component`), `pac`, extensão VS Code do Copilot Studio e qualquer acesso a ambientes. Scripts omitidos.

## Índice de referências
- `references/copilot-studio-workflow/skill.md` — Development workflow for building, syncing, packaging, and shipping Copilot Studio agents. Use this skill when working with Copilot Studio YAML files (agent.mcs.yml, topi…
