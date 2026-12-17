# Project Context 0.1.0 — avaliação local

Data: 17/12/2026. Estado: **em avaliação**, não homologada. Ambiente executado:
Windows, Python 3.14.3, Git 2.53.0. Testes em Python sem bibliotecas externas.
O agente Codex desenvolveu e revisou a implementação; não houve um segundo modelo
independente nem chamadas pagas adicionais para benchmark.

## Evidências executadas

- Suite `evaluations/test-cases/test_project_context.py`: 20 casos; 19 passaram
  e um foi ignorado porque este Windows não permitiu criar symlink sem privilégio.
  Cobertura: modos, contexto rascunho, retomada seletiva sem rehash, fonte alterada,
  inclusão/remoção/rename, staged/commit Git, fallback sem Git, update parcial,
  dependência semântica, documento divergente/ausente, mapeamento alterado,
  revisão/token concorrente, lock, isolamento/rebind, rebuild não destrutivo,
  segredos, limites de tamanho e instalador sem sobrescrita divergente.
- `tools/demo_project_context.py`: oito etapas completas com Git e sem Git.
  Em cada etapa, o CLI inicia processo novo, eliminando memória Python compartilhada.
  São sessões **simuladas por processos**, não novas conversas independentes de IA.
- Feature real na cópia de teste: `cancel_order` aceita pedido open e recusa
  cancelamento repetido. Duas asserções passaram em cada backend.
- Só `pedidos` e `estado` mudaram após a feature; quatro módulos permaneceram
  byte a byte iguais. Mudança posterior de MAX_ITEMS de 10 para 20 foi sinalizada,
  propagada a `estado`, revisada e corrigida. Validação final limpa em ambas as cópias.
- Formato da skill validado pelo `quick_validate.py` do skill-creator e pelo
  validador Node do laboratório. Empacotamento e testes do empacotador verificados.

Métricas detalhadas: [project-context-metrics.json](project-context-metrics.json).

| Medida | Leitura completa | Retomada Git | Retomada sem Git |
| --- | ---: | ---: | ---: |
| Arquivos-fonte carregados pelo modelo | 27 | 0 | 0 |
| Itens de contexto carregados | 0 | 3 | 3 |
| Tokens estimados (caracteres / 4) | 4.772 | 1.545 | 1.537 |
| Redução estimada de texto | — | 67,6% | 67,8% |
| Fontes rehashadas pelo helper na retomada estável | — | 0 | 0 |

Os três itens são SKILL.md, JSON da retomada (contém resumo + índice + diagnóstico)
e um módulo. Portanto, a conta inclui overhead das instruções e diagnóstico,
não apenas o resumo. O helper lê nove arquivos únicos de controle/documentação
para verificar integridade (config, manifesto, resumo e seis módulos), mas não
carrega esses documentos inteiros no modelo. Também enumera as fontes e verifica
metadata. Não é uma afirmação de zero I/O. Updates e validação estrita rehasham
todas as fontes elegíveis; esse custo é deliberado e separado de tokens.

## Interpretação e limites

A fixture tem 27 arquivos pequenos, incluindo 12 procedimentos operacionais
independentes não relevantes à consulta sobre pedidos. Esse desenho permite
verificar seleção, mas favorece ganho em consulta estreita. A baseline é uma
reanálise exaustiva, não a melhor busca seletiva que um agente sem skill poderia
fazer. Tokens são aproximação de tamanho, não tokenizer real; créditos, preço,
latência de modelo e qualidade de respostas não foram medidos. Economia real
depende do projeto, tarefa, cache e comportamento do agente.

O resultado demonstra persistência, invalidação e seleção determinísticas, sem
transferir toda a documentação para o prompt. Não comprova taxa de acionamento,
correção semântica universal nem eficiência em tenants reais. Casos de acionamento
em `evaluations/test-cases/project-context-prompts.md` foram revisados como desenho
de avaliação; não foram executados por modelo independente.

Não atribuímos nota de homologação: faltam avaliação independente, projetos reais
representativos e aprovação formal prevista em `docs/evaluation-standards.md`.
CI Windows/Linux foi adicionada; seu resultado remoto deve ser observado após push.
