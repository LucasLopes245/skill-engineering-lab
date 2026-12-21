# Arquitetura, gatilhos e confiabilidade

Marcas: **[Doc]** documentado pela Microsoft (consultado em 10/12/2026); **[Rec]** recomendação de engenharia; **[Confirmar]** verificar no ambiente. Nada aqui foi executado em tenant.

## Sumário
Modelagem · Gatilhos · Concorrência e idempotência · Falhas e retry · Execução longa · Limites estruturais · Refatoração

## Modelagem [Rec]
- Identificar evento, efeitos, atores, pré-condições, estados terminais, volume e prazo.
- Fluxo simples não precisa de máquina de estados. Em processo com várias etapas, separar estado de negócio, decisão, comunicação e conclusão humana; listar quem escreve cada campo e cada transição (origem, destino, pré-condição, efeito), incluindo rejeição, cancelamento, não aplicável e atraso.
- Salvar dados, solicitar execução e confirmar conclusão são eventos diferentes.
- Ramo `Else` não é autorização implícita: separe "já processado", "dispensado" e "precisa processar".
- Em junções paralelas (A **e** B concluídos), teste os caminhos de exceção: se uma tarefa é dispensada, algo precisa satisfazer a junção.

## Gatilhos
- [Doc] Trigger condition impede a execução quando falsa e **não gera histórico de execução**. Ao investigar "o fluxo não rodou", revise as condições de gatilho antes de procurar run.
- [Doc] Um `Condition` interno não impede o disparo; a execução consome requisições.
- [Doc] Cada trigger condition começa com `@`. Várias condições são combinadas com E; para OU use uma única `@or(...)`.
- Configuração: abrir o gatilho > **Settings** > **Trigger conditions** > **+ Add** (nomes variam entre os designers).

Choice simples + coluna Sim/Não (nomes sintéticos; confirmar nomes internos e tipos). Cole a expressão inteira, em um único campo de trigger condition: o `@` aparece só no começo, nunca antes de funções internas.

**Cenário 1 — disparar somente com a flag estritamente `false`** (itens sem valor não disparam):
```text
@and(equals(triggerBody()?['Etapa']?['Value'],'Aprovado'), equals(triggerBody()?['Notificado'],false))
```
**Cenário 2 — disparar com a flag `false` ou nula** (inclui itens antigos sem valor):
```text
@and(equals(triggerBody()?['Etapa']?['Value'],'Aprovado'), equals(coalesce(triggerBody()?['Notificado'],false),false))
```
`null` não é igual a `false`: escolha o cenário pela regra de negócio. Alternativa ao cenário 2 é definir valor padrão na coluna e corrigir os itens antigos, com autorização do responsável. Teste `true`, `false` e vazio. Dentro de uma expressão escreva `not(...)`, nunca `@not(...)`, e não responda "sim" à pergunta sobre `@not` interno: o `@` só abre a expressão. Forma equivalente ao cenário 2: `not(equals(triggerBody()?['Notificado'],true))`.

- **Loop por autoatualização:** fluxo em "criado ou modificado" que atualiza o próprio item dispara de novo. [Rec] Remova a escrita desnecessária ou garanta que a trigger condition fique falsa após a escrita. Teste que a segunda execução não ocorre.
- Estado atual não é transição. Para saber se uma coluna mudou, avalie `Get changes for an item or a file (properties only)`: [Doc] exige versionamento ativo e recebe `Since` (token de janela do gatilho, rótulo de versão ou data ISO 8601).

## Concorrência e idempotência
- [Rec] Flag gravada depois do efeito reduz repetição, mas **não é lock**: duas execuções podem ler o mesmo valor, e uma falha entre o efeito e a gravação duplica no reprocessamento. Flag gravada antes pode perder trabalho se o efeito falhar.
- [Doc] Concurrency Control do gatilho aceita de 1 a 100 (padrão 25 quando ligado) e **só pode ser desfeito excluindo e recriando o gatilho**. Avise o usuário antes de recomendar. Com ele ligado, a fila de espera é limitada (10 + grau de paralelismo) e o split on é limitado a 100 itens.
- [Rec] Concorrência 1 só serializa aquele fluxo: não protege contra outros fluxos, apps, edições manuais ou reenvios. Com aprovações longas, bloqueia casos não relacionados.
- [Rec] Para efeito crítico: chave de operação estável (`<ProcessoId>:<Operacao>:<Revisao>`), registro com restrição de unicidade (por exemplo, coluna com valores exclusivos em uma lista de operações, [Confirmar] o comportamento em conflito), estados `Pendente → Em processamento → Concluído | Falha | Revisão`, ID externo persistido assim que conhecido e reconciliação. Não prometa exactly-once.
- `workflow()?['run']?['name']` serve para correlação, não como chave de negócio.
- [Rec] Histórico por concatenação em campo de texto perde atualizações concorrentes; prefira um registro por evento.

## Falhas e retry
- [Rec] Scopes `Try`, `Catch` e `Finally` com **Configure run after**. [Doc] Os estados disponíveis são sucesso, falha, ignorado e tempo esgotado. Configure `Catch` para falha e tempo esgotado; inclua ignorado só quando fizer sentido.
- [Doc] `result('Try')` retorna resultados das ações de primeiro nível do scope, não das aninhadas. Combine com `Filter array` para extrair a falha.
- [Rec] No ramo de falha, não leia o corpo de uma ação que falhou ou foi ignorada (por exemplo, `Parse JSON`): o próprio tratamento falha.
- [Rec] Termine com `Terminate` = Failed quando a execução não atingiu o objetivo; não mascare erro como sucesso.
- [Doc] O retry padrão depende do perfil de desempenho (até 2 tentativas no perfil baixo, até 12 nos médio e alto). [Rec] Em ação não idempotente (enviar, criar, pagar), revise **Settings > Retry policy**; considere `None` com reconciliação explícita. Respeite `Retry-After` em 429/503. Não repita cegamente 400, 401 ou 403.
- [Rec] Reprocessar por efeito, com motivo, autorização e checagem do resultado externo. Não zerar todas as flags.

## Execução longa e recorrência
- [Doc] Uma execução dura no máximo 30 dias, incluindo esperas por aprovação; depois disso as etapas pendentes expiram. Processos que podem passar disso precisam persistir o estado e continuar em outro fluxo.
- [Rec] Recorrência que filtra "data = hoje" perde itens se o fluxo não rodar. Avalie "data <= hoje e ainda pendente", com limite de atraso e revisão humana para efeitos sensíveis. Não altere a regra sem confirmação do responsável.
- [Rec] Em operação assíncrona externa, persista o ID do job ao recebê-lo, consulte o resultado com tempo limite e não dispare outro job antes de reconciliar.

## Limites estruturais [Doc]
500 ações por fluxo; 8 níveis de aninhamento; 8.192 caracteres por expressão; `Apply to each` com concorrência padrão 1 (máximo 50); `Do until` com padrão 60 iterações (máximo 5.000). Limites mudam: confira a página oficial.

## Refatoração [Rec]
Mapear leitores e escritores, contratos de entrada e saída, referências a nomes de ações (renomear ação altera expressões) e componentes dependentes. Mudar uma responsabilidade por vez, testar legado e substituto sem duplicar efeitos e não excluir componente com base apenas em um export.

## Fontes
- https://learn.microsoft.com/en-us/power-automate/limits-and-config
- https://learn.microsoft.com/en-us/power-automate/customize-triggers
- https://learn.microsoft.com/en-us/power-automate/guidance/coding-guidelines/error-handling
- https://learn.microsoft.com/en-us/connectors/sharepoint/
