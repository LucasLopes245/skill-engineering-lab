# Aprovações e notificações

## Desenho da aprovação [Rec]
Defina: quem tem autoridade, tipo (primeira resposta ou todos; sequência), o que está sendo aprovado e em qual revisão, prazo, exceções e o que acontece sem resposta.

## Escolha das ações
- [Doc] `Start and wait for an approval` cria e aguarda. `Create an approval` cria sem aguardar; combine com `Wait for an approval` quando precisar gravar o ID antes da espera.
- [Doc] Nos tipos Basic e Await all, as respostas são `Approve` e `Reject`, sensíveis a maiúsculas.
- [Doc] A execução expira em 30 dias. Para aprovações que podem passar disso, a documentação recomenda guardar as aprovações no Dataverse e separar em dois fluxos.
- [Rec] Para prazos menores, configure o **Timeout** da ação e trate "tempo esgotado" em um ramo próprio.

## Output
O conector declara dinâmica a saída das aprovações comuns. As formas abaixo são usuais, **a confirmar no output bruto**:
```text
body('Start_and_wait_for_an_approval')?['outcome']
body('Start_and_wait_for_an_approval')?['responses']
```
- `responses` é array. Para um único aprovador, com quantidade confirmada maior que zero:
```text
coalesce(first(body('Start_and_wait_for_an_approval')?['responses'])?['comments'],'Sem comentário')
```
- Com vários aprovadores, percorra o array; não suponha que o primeiro representa a decisão.
- Comentário vazio é normal. Se a decisão veio de ramos diferentes, normalize cada ramo (mesmas variáveis ou Compose) antes de combinar; não leia output de ramo ignorado.
- [Doc] Datas das aprovações são exibidas em UTC.

## Estado e concorrência [Rec]
- Grave o ID da aprovação e a revisão aprovada.
- Após a espera, releia o item: se foi cancelado ou alterado, a resposta antiga não reabre nem avança.
- Impeça segunda aprovação para a mesma revisão (ver idempotência em `flow-architecture-and-reliability.md`).
- Decisão e notificação são efeitos distintos: falha de e-mail não apaga a decisão nem justifica nova aprovação.
- Operação protegida executada por agente ou serviço: o executor verifica por conta própria a aprovação persistida (ID, revisão, aprovador, escopo). `approved=true` informado pelo modelo ou hash gerado no mesmo contexto não é prova.

## Notificações [Rec]
- Valide destinatários; sem destinatário, registre exceção. Não use destinatário alternativo não autorizado para conteúdo sensível, nem marque como enviado o que não foi.
- Modele "enviado", "dispensado", "sem destinatário" e "falhou" separadamente. Notificação administrativa sem anexo somente a destinatário autorizado, com mínimo de dados pessoais. Para reprocessar pendência, exija destinatário preenchido e estado elegível, proteja contra autoatualização e corrida; não basta excluir o estado Enviado. Trigger condition usa WDL (um @ inicial), não OData.
- Mensagem: referência do caso, ação esperada, prazo e link autenticado; mínimo de dado pessoal.
- Teams: diferencie postar um cartão de postar e **aguardar resposta**; confirme a versão de Adaptive Card suportada. Um cartão informativo não é aprovação.
- Escape texto dinâmico em HTML e JSON. Enviar um link não cria reunião: nomeie o estado pelo que realmente aconteceu.

## Fontes (10/12/2026)
- https://learn.microsoft.com/en-us/power-automate/modern-approvals
- https://learn.microsoft.com/en-us/connectors/approvals/
- https://learn.microsoft.com/en-us/power-automate/limits-and-config
