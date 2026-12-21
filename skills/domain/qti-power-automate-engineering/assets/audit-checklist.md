# Auditoria
Fonte e versão analisadas: ______  Tipo de análise: estática / com histórico / com testes

## Verificações
- [ ] Gatilhos, trigger conditions e risco de autoativação
- [ ] Escritores de cada campo, estados, transições e junções
- [ ] Tipos, cardinalidade, escopo e expressões
- [ ] `first()` sem guarda, ramos padrão e `Else` implícitos
- [ ] Concorrência, idempotência, retry em ações não idempotentes
- [ ] Tratamento de erro, run after e tratamento que lê output inexistente
- [ ] Aprovações: revisão, releitura, resposta atrasada, limite de 30 dias
- [ ] Datas, fuso e itens atrasados
- [ ] Volume, paginação, limiar, N+1, throttling
- [ ] Segurança: permissões, dados em logs, segredos, gatilhos HTTP
- [ ] Referências de conexão, variáveis, valores fixos e recursos externos
- [ ] Fluxos legados que concorrem com substitutos

## Achados
| ID | Achado | Classe (confirmado, estático, hipótese, recomendação) | Evidência | Impacto | Correção | Teste |
|---|---|---|---|---|---|---|

## Não verificado
