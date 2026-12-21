# Catálogo de casos técnicos

Casos anonimizados e generalizados. **Nenhum foi reproduzido ou homologado**: use-os como hipóteses a confirmar com a evidência do usuário. Abra apenas o caso que corresponde ao sintoma.

Ao usar um caso, explique ao usuário o aprendizado correspondente; não cite "C2" ou "caso C5": ele não vê este catálogo.

Origem: **erro relatado** (mensagem observada), **relato** (comportamento descrito), **achado estático** (caminho visível na definição, sem ocorrência comprovada).

## Sumário
C1 Notificações repetidas · C2 InvalidTemplate com array · C3 Person e escopo de loop · C4 Referência de conexão ausente · C5 Aprovação concorrente ou atrasada · C6 Consultas N+1 · C7 Paginação e limiar · C8 Job concluído sem resultado

## C1 — Loop e notificações duplicadas
- **Contexto:** gatilho "criado ou modificado" e escrita no próprio item. Origem: relato.
- **Sintoma:** execuções em sequência e e-mails repetidos.
- **Evidência necessária:** histórico com horários, trigger conditions, ações que atualizam o item, valor das flags.
- **Causa:** comprovada quando a escrita redispara o gatilho e nada o impede. Hipóteses alternativas: duas execuções simultâneas, retry de ação de envio, reenvio manual, dois fluxos.
- **Solução:** remover a escrita desnecessária; trigger condition que fique falsa após o processamento; para efeito crítico, chave de operação e reconciliação.
- **Limitações:** flag não é lock; remover um Update não impede reenvio por outras edições.
- **Teste:** editar campo irrelevante e repetir cada estado: nenhum novo envio.

## C2 — InvalidTemplate por acesso a propriedade de array
- **Contexto:** leitura de respostas de aprovação após ramos alternativos. Origem: erro relatado.
- **Sintoma:** `Array elements can only be selected using an integer index`.
- **Evidência necessária:** mensagem completa, output bruto da ação referenciada, posição em relação a loops e ramos.
- **Causa:** comprovada pela mensagem: algum valor é array onde se espera objeto. Qual ação ou ramo é **hipótese** até ver o output.
- **Solução:** conferir a raiz do output; validar quantidade; acessar o elemento correto; normalizar cada ramo antes de combinar.
- **Limitações:** não há correção final confirmada no caso original; `coalesce` entre caminhos inválidos não resolve.
- **Teste:** aprovar e rejeitar, com e sem comentário, em cada ramo.

## C3 — Person, Claims e escopo de loop
- **Contexto:** responsável obtido por `Get items`, com valor alternativo do gatilho. Origem: dúvida de configuração (não foi falha executada).
- **Sintoma:** `items()` indisponível fora do loop, campo Person vazio ou loop criado sem querer.
- **Evidência necessária:** quantidade de registros possível, output de `Get items`, tipo da coluna.
- **Causa:** hipótese: escopo ou cardinalidade não tratados.
- **Solução:** decidir 0/1/N; para um registro, `first()` dentro do ramo validado; fallback explícito (ver `person-and-complex-fields.md`).
- **Limitações:** formatos de gravação precisam ser confirmados.
- **Teste:** zero, um e dois registros; responsável vazio; ambos vazios.

## C4 — Referências de conexão ausentes em Solution
- **Contexto:** importação em outro ambiente. Origem: erro relatado, desfecho desconhecido.
- **Sintoma:** aviso de que informações de conector estão ausentes da Solution; trocar a conexão não resolve.
- **Evidência necessária:** mensagem completa; referências usadas pelos fluxos contra as incluídas na Solution.
- **Causa:** hipótese provável: referência não declarada ou dependência ausente. Referência não é a conexão autenticada.
- **Solução:** corrigir a associação no ambiente de origem, incluir dependências, reexportar e mapear no destino. Não editar o ZIP.
- **Limitações:** pode haver outras causas (versão anterior no destino, DLP, permissão).
- **Teste:** importação em ambiente limpo, ativação e smoke test.

## C5 — Aprovações concorrentes e respostas atrasadas
- **Contexto:** flag gravada somente depois da espera. Origem: achado estático.
- **Sintoma esperado:** aprovação duplicada, ou resposta antiga sobrescrevendo cancelamento.
- **Evidência necessária:** momento em que as flags são gravadas, o que roda após a espera, outros escritores do item.
- **Causa:** hipótese sustentada pelo desenho; não observada em execução.
- **Solução:** reservar o estado antes de criar a aprovação, gravar o ID, reler antes de decidir e rejeitar resposta de revisão superada. Tratar `Else` de dispensa separado de "já enviado".
- **Limitações:** reler não é controle atômico; escrita condicional pode ser necessária (ver ETag em `sharepoint-rest-api.md`).
- **Teste:** duas edições simultâneas; cancelar durante a espera; responder depois.

## C6 — Consultas N+1
- **Contexto:** consultas de dimensões dentro de loop de registros. Origem: relato de refatoração.
- **Sintoma:** lentidão crescente com o volume, throttling, tempo limite em fluxo chamado por agente.
- **Evidência necessária:** duração por ação, chamadas por item, volume.
- **Causa:** hipótese até medir: chamadas remotas repetidas.
- **Solução:** consultar por conjunto, projetar e deduplicar IDs, associar localmente, agregar no grão original.
- **Limitações:** não há comparação controlada no caso original; o ganho depende dos dados.
- **Teste:** mesmo conjunto antes e depois: IDs, totais, estados e duração.

## C7 — Paginação e limiar do SharePoint
- **Contexto:** lista acima de 5.000 itens, filtro em coluna sem índice. Origem: relato de consulta falhando.
- **Sintoma:** erro de limiar, resultado vazio ou parcial.
- **Evidência necessária:** `ItemCount`, índice das colunas filtradas (REST), `Top Count`, paginação, mensagem.
- **Causa:** comprovada somente com a mensagem de limiar ou com a contagem divergente; paginação, índice e limiar são problemas distintos.
- **Solução:** filtrar por coluna indexada e seletiva, habilitar paginação, reconciliar contagem; leitura por faixas de ID como apoio.
- **Limitações:** faixas de ID não formam snapshot; criar índice em lista grande exige o responsável.
- **Teste:** recorte pequeno em lista grande; recorte acima de 5.000; resultado esperado conhecido.

## C8 — Azure Automation: sucesso técnico e sucesso funcional
- **Contexto:** fluxo cria job e lê a saída. Origem: relato.
- **Sintoma:** job `Completed` sem que o efeito esperado tenha ocorrido; ou falha em uma etapa com as seguintes ignoradas.
- **Evidência necessária:** saída estruturada do job, modo (simulação ou execução), resultado por etapa, estado no sistema de destino.
- **Causa:** o status do job não descreve o resultado de negócio. A causa de um erro específico (por exemplo, 404) permanece hipótese até investigar.
- **Solução:** contrato de saída com sucesso, modo e resultado por etapa; validar cada um; guardar o ID do job; reconciliar antes de repetir.
- **Limitações:** não há receita de permissões nem script aqui.
- **Teste:** simulação, falha em uma etapa, saída inválida, tempo limite.
