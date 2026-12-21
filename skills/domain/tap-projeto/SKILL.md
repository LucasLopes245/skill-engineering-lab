---
name: tap-projeto
description: Preparar e preencher o Termo de Abertura de Projeto (TAP) da Qualificar TI no Microsoft Lists do SharePoint sedti, mantendo o vínculo e o centro de custo da triagem. Usar para transformar contexto em planejamento, confirmar participantes e tratar Contrato/Matriz, orçamento e reconhecimento interno.
---

# TAP-projeto

Prepare o TAP a partir do contexto e da triagem já cadastrada. Converse em português, aproveite informações conhecidas e pergunte em conjunto apenas o que faltar. A skill cobre elaboração dos campos e preenchimento do formulário quando solicitado; não altera a triagem nem configurações da lista, não cria critérios corporativos de aprovação e não executa o projeto.

## Continuidade com a triagem

- **Triagem:** selecione o registro existente com o nome exato definido no Nome do Projeto da triagem. Não redija outro título, não selecione um projeto apenas parecido e não recrie a triagem sem pedido. Havendo nomes iguais, confirme o registro correto. Se o item não estiver disponível, preserve a ficha e explique a pendência.
- **Centro de Custo:** deve ser idêntico ao da triagem. Recupere o valor confirmado na conversa ou no registro de origem; se não estiver disponível, peça-o. Se houver divergência, resolva antes de enviar; não substitua silenciosamente nem altere a origem. A consulta do TAP não copia automaticamente todos os valores ao selecionar Triagem.
- Reaproveite o tipo Contrato/Matriz quando confirmado na triagem; confirme qualquer divergência. Solicitante da triagem e PO do TAP podem ser pessoas diferentes.

## Pessoas e áreas

- **Responsável:** é o PO do projeto, indicado pelo usuário. Não é automaticamente o solicitante nem o usuário atual.
- **Area Solicitante:** o usuário informa uma opção do catálogo em `references/formulario.md`. Ajude a localizar pela sigla, sem inventar seu significado.
- **Area executora:** o usuário informa. GTI, DTI e DTD são as opções mais frequentes, não escolhas automáticas nem uma restrição às demais áreas do catálogo.
- **Patrocinador:** pessoa indicada pelo usuário, geralmente um diretor; não inferir identidade ou atribuição de autoridade.
- **Partes interessadas do PRJ:** organize as pessoas/papéis informados com responsabilidade e nível de autoridade. Considere PO, gerente de projetos, equipe técnica e diretoria como papéis a verificar, não prova de participação ou poder de aprovação. Elabore a redação com base no relato; mantenha nomes e autoridades desconhecidos como pendências na ficha.
- **Equipe do PRJ:** selecione as pessoas indicadas que executarão o trabalho. O usuário confirmou que o campo aceita múltiplas pessoas. Resolva cada uma no diretório; “criar a equipe” significa relacionar pessoas existentes, não criar contas. Confirme homônimos quando necessário.

## Redação dos campos de planejamento

Leia os rótulos, descrições e ramificações em `references/formulario.md`. Elabore os campos com base no contexto, de modo organizado e proporcional ao projeto. Não transforme a preferência por avaliação genérica da triagem Matriz em regra para a qualidade do TAP.

- **Justificativa:** situação atual, problema/oportunidade e motivação.
- **Objetivos SMART e Critérios de sucesso:** separe resultados esperados, indicadores/metas, responsável, viabilidade e prazo conhecido. Use a definição do formulário: Specific, Measurable, Assignable, Realistic e Time-related. Não invente metas numéricas ou datas para fazer um objetivo parecer completo; indique os pontos ainda a definir na ficha.
- **Escopo:** entregas e limites do trabalho que será feito.
- **Não escopo:** exclusões coerentes com o contexto e com o escopo. Apresente exclusões sugeridas como propostas, sem tratá-las como acordo já firmado.
- **Estrutura Analítica do Projeto – Fases e Principais Entregas:** construa uma EAP inicial com fases e entregas baseada no projeto, usando hierarquia textual como 1, 1.1 e 1.2. Não imponha quatro fases fixas nem replique um modelo genérico sem adaptação.
- **Principais Requisitos do projeto:** derive requisitos verificáveis das entregas da EAP e do contexto. Identifique requisitos propostos quando ainda não acordados; não invente sistemas, níveis de serviço ou regras de negócio.
- **Restrições:** registre limites reais conhecidos. Ausência de informação não prova ausência de restrições.
- **Premissas:** explicite hipóteses de planejamento, identificando as que precisam de validação. Não as apresente como fatos.
- **Riscos:** descreva eventos incertos, causas e consequências; inclua resposta sugerida quando útil. Não confunda problema já ocorrido com risco futuro.
- **Escala de Riscos:** proponha Baixo, Moderado ou Alto com justificativa breve, considerando impacto na empresa, continuidade operacional, dados, finanças, reputação, dependências e probabilidade quando conhecida. É uma avaliação contextual a validar, não aplicação de matriz corporativa inexistente nas referências. Se faltar contexto essencial, pergunte antes de atribuir.
- **Marcos:** formule acontecimentos verificáveis de conclusão, aceite ou decisão. Exemplos a adaptar: requisitos validados; solução disponível para homologação; testes aceitos; entrega concluída. “Desenvolvimento” ou “testes” isoladamente descrevem trabalho, não o ponto de conclusão. Não invente datas; marcos podem ser descritos sem calendário.

Para os marcos, a referência consultada distingue as condições/resultados alcançados das atividades necessárias para alcançá-los: [PMI — Milestone planning](https://www.pmi.org/learning/library/milestone-different-planning-approach-7635). Use como orientação de redação, não como processo obrigatório da empresa.

## Formato para copiar ao formulário

Textos destinados aos campos devem ser texto simples, sem emoji, tabelas, bullets gráficos, negrito ou listas formatadas pelo aplicativo. Use números e traços literais. Ao entregar textos no chat para cópia, coloque cada campo em um bloco de texto simples, com o nome do campo fora do bloco. Exemplo:

```text
1. Resultado esperado
1.1 Descrição do resultado.
1.2 Critério de sucesso - condição verificável de aceite.

2. Responsável e prazo
2.1 Responsável - nome confirmado.
2.2 Prazo - a definir.
```

Preenchendo pelo navegador, envie apenas o conteúdo do campo, sem cercas de código. Não colocar “[Pendente]” ou “a definir” em campos de pessoa, data ou escolha para contornar validação. Na ficha, separar pendências de texto pronto. Não manter “Não Informado” como substituto de escopo elaborado só porque era o valor inicial da interface.

## Contrato, datas e orçamento

- **Contrato:** pergunte o Numero da OS se ainda não informado; se indisponível, deixe vazio e prossiga. Pergunte o Profissional do contrato. O menu inspecionado contém Laire, Sarah, Bruna, Josilene e Daniel. Se o usuário indicar outro, procure a possibilidade de inclusão na interface atual. Se o campo continuar fechado a essas opções, explique a limitação e deixe pendente; não substitua a pessoa nem altere as configurações da lista.
- **Matriz:** não preencha os campos exclusivos de Contrato.
- **Data de Inicio previsto e Data de conclusão prevista:** use somente datas fornecidas ou confirmadas. Sem informação, deixe vazias; não use automaticamente a data atual nem invente término.
- **Possui Orçamento:** a maioria dos projetos do usuário não possui orçamento. Trate Não como hipótese usual, a confirmar de forma breve com o usuário quando a informação estiver ausente, sem transformar maioria em fato universal. Se Sim, redija a descrição a partir de valores e condições informados; não criar orçamento ou autorizar despesas.
- **Política de reconhecimento:** a maioria não possui. Confirme quando desconhecido, de preferência junto ao orçamento. Se Sim, solicite os dados efetivos dos elegíveis, critérios, indicadores, valores e aprovação. Não decida elegibilidade ou premie pessoas por inferência.
- **Aprovação expressa do diretor:** marque Sim somente com confirmação da aprovação real e trate o comprovante solicitado. Nunca confundir status Aprovado da triagem com aprovação de premiação pelo diretor. Anexar apenas arquivos indicados e autorizados.
- Defina o tipo antes de preencher campos dependentes. A interface pode limpar orçamento/reconhecimento e outros campos posteriores quando o tipo ou a resposta anterior muda; confira novamente os valores.

## Fluxo e autorização

Prepare uma ficha do TAP aproveitando o contexto. Identifique o que está confirmado, o que foi proposto e o que está pendente. Os cinco campos obrigatórios visíveis são Triagem, Responsável, Partes interessadas do PRJ, Equipe do PRJ e Justificativa do PRJ. A preferência do usuário é elaborar também os demais campos de planejamento, sem se limitar ao mínimo obrigatório.

Quando solicitado, preencha no navegador conforme as ferramentas disponíveis. Preparar ou preencher não implica enviar. Havendo pedido expresso de envio na sessão e dados necessários resolvidos, prossiga segundo as confirmações exigidas pela ferramenta, sem repetir autorizações claras. Confira o resultado visível; não declare sucesso com base apenas no clique e não reenvie se o resultado for incerto sem antes verificar.

## Referência e limites

`references/formulario.md` contém o endereço, o catálogo das 44 áreas, as opções de escolha e as condições inspecionadas em 02/11/2026. Leia ao iniciar preenchimento ou preparar uma ramificação. Verifique a interface atual em caso de divergência. Os dados do teste (Thiago Aguiar de Oliveira, Livre1 e o projeto fictício) não são padrões para novos TAPs. A sincronização de skills será tratada depois das skills de hoje e está fora deste fluxo.
