# Procedimento sintético: notificacoes

## Escopo
Este documento descreve o contrato planejado do componente notificacoes. O componente
não está implementado no exemplo. Sua presença permite testar que uma consulta
sobre pedidos não carrega documentação operacional independente.

## Entrada e validação
A solicitação precisa de identificador lógico, data de criação e referência ao
pedido. Rejeitar identificador ausente. Nunca incluir conteúdo pessoal no log.
Deduplicar pelo identificador antes de registrar um novo processamento.

## Processamento
Receber a solicitação, validar os campos e registrar estado recebido. Uma falha
transitória pode ser repetida até 2 vezes; após isso, marcar pendente de
revisão. O contrato externo ainda deve ser definido antes de uma implementação.

## Saída e observabilidade
Emitir resultado com id lógico, estado e código do motivo. Não retornar detalhes
internos de uma exceção ao consumidor. Medir contagem de falhas e duração por
tipo de operação, preservando a distinção entre falha técnica e regra de negócio.

## Critérios de aceitação
- Entrada repetida não duplica o processamento.
- Entrada inválida permanece identificável sem dados sensíveis.
- Falha transitória termina após o limite previsto.
- Alteração deste contrato não muda o limite MAX_ITEMS de pedidos.

## Pendências
Confirmar proprietário, armazenamento, integração e critérios de retry antes
de implementar. Nenhum desses fatos representa um sistema de produção.
