# Casos de acionamento — revisão manual, não execução independente de modelo

| Pedido | Comportamento esperado |
| --- | --- |
| Use project-context para retomar pedidos e consultar o limite. | Resume; resumo + módulo pedidos; conferir deriva antes de afirmar limite. |
| Inicialize contexto deste export do Power Automate. | Levantamento do export sanitizado, registrar data e limite da cobertura remota. |
| Atualize apenas a documentação da regra alterada. | Conferir impacto, atualizar módulo afetado e resumo se necessário. |
| Explique o que é Python. | Não invocar a skill. |
| Corrija um typo neste arquivo sem manter contexto. | Atender edição; não expandir para levantamento completo. |
| Continue o projeto. | Localizar contexto e começar por nível 1; identificar tarefa antes de escolher detalhes. |

Estes casos orientam avaliação futura de roteamento pelo modelo. Não representam
taxa medida de acionamento nem homologação. Os testes Python comprovam o mecanismo
de seleção e persistência, não decisões de um modelo em sessões reais independentes.
