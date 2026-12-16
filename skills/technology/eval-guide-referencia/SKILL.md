---
name: eval-guide-referencia
description: Metodologia de avaliação de agentes Copilot Studio: planejar evals, gerar casos, interpretar resultados e triar falhas. Sem execução de testes.
license: MIT
---

# Eval Guide — referência

**Tipo:** Adaptação (referência documental). Camada de conhecimento extraída de material público da Microsoft; **não é** a ferramenta original.
**Fonte:** microsoft/eval-guide (commit `3539709`). **Licença:** MIT. Texto original preservado em `references/`; ver `NOTICE.md`.

## Como usar
- Use os arquivos em `references/` como **conhecimento de apoio**: consulte o índice abaixo, abra apenas o arquivo pertinente e responda com base nele.
- Os textos originais foram escritos para um agente com ferramentas (MCP, CLI, scripts). **Neste ambiente essas ferramentas não existem.** Ao encontrar instruções para executar comandos, chamar ferramentas MCP, autenticar ou publicar, trate-as como descrição do procedimento: explique ao usuário o que seria feito e quem deve executar. Nunca afirme que algo foi executado, publicado, conectado ou testado.
- Não invente dados de ambiente, IDs, URLs ou resultados. Peça ao usuário o que faltar.

## Disponível
Planejamento de suítes, geração de casos de teste, critérios de veredito (SHIP/ITERATE/BLOCK), triagem e FAQ metodológico, em Markdown.

## Indisponível neste pacote
Painéis HTML interativos, scripts Python/Node, execução de evals no Copilot Studio e leitura de resultados reais. Os scripts não foram incluídos.

## Índice de referências
- `references/eval-guide/skill.md` — Eval enablement accelerator — help customers think through "what does good look like" for their AI agent, then generate a structured eval plan and test cases they can use…
- `references/eval-suite-planner/skill.md` — Plan standalone — populates the Eval Suite Planning & Logging Template from an Agent Vision or plain-English agent description. Grounded in Practical Guidance on Agent Ev…
- `references/eval-generator/skill.md` — Generate standalone — turns the populated Eval Suite Planning workbook (output of `/eval-suite-planner`) into concrete capability eval sets and trust & safety eval sets. …
- `references/eval-result-interpreter/skill.md` — Analyzes Copilot Studio evaluation results using Practical Guidance on Agent Evaluation's 10-step playbook (Steps 6, 7, and 9) plus Microsoft's triage diagnostics. Return…
- `references/eval-triage-and-improvement/skill.md` — 'Use this skill when the user''s Copilot Studio agent evaluations have come back and they need to interpret scores, diagnose root causes of underperforming test cases, fi…
- `references/eval-faq/skill.md` — Answers AI agent evaluation methodology questions with practical, opinionated guidance grounded primarily in Microsoft's agent evaluation ecosystem (MS Learn, Eval Scenar…
