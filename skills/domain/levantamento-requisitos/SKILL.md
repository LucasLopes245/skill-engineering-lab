---
name: levantamento-requisitos
description: Transformar transcrições de reuniões do Teams e contexto de demandas da Qualificar TI em levantamento de requisitos para validação pelo solicitante. Usar para organizar necessidades, escopo, processos, requisitos, regras de negócio, exceções, critérios de aceite e pendências, sem presumir aprovação ou viabilidade técnica demonstrada.
---

# Levantamento de requisitos

Produza uma devolutiva que permita ao solicitante verificar se sua necessidade foi compreendida. O fluxo do usuário é reunião no Teams, discussão inicial da demanda e análise posterior da transcrição nesta skill. A transcrição e o contexto fornecido são suficientes para iniciar uma primeira versão, mesmo incompletos. Não exigir uma nova entrevista antes de organizar o material disponível.

Use a estrutura em `references/estrutura.md`, derivada do documento real do usuário e aprimorada para validação, como roteiro de análise e cobertura, não como obrigação de exibir todas as seções na devolutiva. O modelo é autocontido: não precisa acessar o SharePoint a cada execução. O usuário poderá chamar **$levantamento-requisitos**. A saída padrão é um documento textual para revisão no chat; gere Word ou outro arquivo apenas quando solicitado e conforme as ferramentas apropriadas.

## Leitura e análise

1. Identifique contexto, participantes, fontes e datas efetivamente disponíveis. Preserve o nome já definido na triagem/TAP se fornecido; caso não exista, proponha nome preliminar e identifique-o como proposta.
2. Reconstrua a necessidade e o resultado esperado antes de descrever solução. Separe problema, pedido do solicitante, sugestão técnica e decisão explícita. Comentários imediatos do analista na reunião não são compromissos automaticamente aceitos.
3. Identifique o processo atual: gatilho, atores, entradas, sistemas, passos, decisões, saída e exceções. Não invente uma etapa para completar o fluxo. Diferencie o processo futuro discutido de sugestões novas.
4. Reconheça ruído de transcrição, siglas sem definição, erros prováveis, falas ambíguas e contradições. Não atribua declarações a alguém quando a identificação for incerta. Registre a interpretação e a pergunta correspondente, sem corrigir silenciosamente informação relevante. Uma fala posterior não substitui outra como decisão final sem evidência de acordo.
5. Extraia requisitos individualmente e vincule-os à necessidade e à evidência. Para cada requisito, use um ID estável, descrição clara, tipo, origem, situação, prioridade se conhecida e critério de aceite. Mantenha IDs em revisões; requisitos removidos devem ser identificados, não reutilizados para outra necessidade.
6. Separe requisitos funcionais, requisitos de qualidade, regras de negócio, dados/integrações e restrições quando aplicável. Não crie listas genéricas de funcionalidades ou tecnologia sem vínculo com a demanda. Para automações, verifique apenas os aspectos pertinentes: execução manual/agendada, volumes, permissões, entradas/saídas, validação de dados, duplicidade, falhas, reprocessamento, notificações, auditoria e suporte. Para BI/dados, considere métricas, granularidade, fontes, filtros, atualização e reconciliação quando pertinentes. Lacunas viram perguntas, não requisitos inventados.
7. Redija critérios de aceite observáveis, incluindo cenário normal e exceções relevantes. Use condição, ação e resultado esperado quando útil. Números, tolerâncias, prazos e responsáveis não informados ficam a definir; propostas de critérios são identificadas como propostas até confirmação.
8. Verifique coerência entre objetivo, escopo, processo proposto e requisitos. Identifique dependências, conflitos, decisões e pendências que afetam o aceite ou a execução.

## Evidência, situação e validação

Use estados claros: **Relatado**, **Proposto para validação**, **Pendente de esclarecimento** e **Validado pelo solicitante**. Relatado significa que consta da fonte; não implica aprovação. Validado exige confirmação explícita com identificação de pessoa, data e versão ou itens abrangidos quando disponíveis. Ausência de resposta não é aprovação.

Referencie participante e timestamp reais quando presentes. Sem timestamps, cite trecho curto ou seção/turno identificável da transcrição, sem fabricar localização. Uma fonte comum pode ser referenciada por código para evitar repetir longos trechos. Não reproduza transcrição integral nem credenciais; preserve somente o contexto necessário à compreensão.

Recomendações novas podem ser úteis, mas devem ficar separadas dos requisitos relatados e não ampliar o escopo como se tivessem sido solicitadas. Premissas devem estar explicitamente identificadas. Não afirmar viabilidade, integração disponível, prazo de entrega ou orçamento aprovado só com base em uma reunião. Avalie viabilidade inicial como indícios, condições e verificações necessárias.

## Pendências e conversa

Classifique pendências por consequência, não pelo grau de detalhe:

- Crítica: impede compreender/validar uma necessidade essencial ou avançar com segurança no escopo, acesso, regra ou decisão central.
- Relevante: afeta detalhamento, estimativa, desenho ou aceite, mas permite discutir a versão inicial.
- Complementar: refinamento editorial ou informação de menor impacto.

Cada pendência deve ter ID, pergunta objetiva, impacto e responsável por responder se conhecido. Se desconhecido, escrever “a definir”. Diferencie dependência externa de informação pendente. Não atribua responsáveis nem prazos sem confirmação.

Entregue a primeira versão com o que já existe e destaque primeiro as poucas perguntas que desbloqueiam as principais decisões. Não obrigue o usuário a responder todo o documento antes de obter a devolutiva. Caso ele deixe uma questão pendente, mantenha-a registrada e continue no que for possível.

## Entrega e revisão

Priorize a rapidez e a facilidade de validação pelo solicitante. A devolutiva deve ser curta, direta e acessível a quem conhece o negócio, sem exigir conhecimento técnico. Faça a análise completa, mas apresente somente o necessário para confirmar a necessidade, o que será atendido, os limites, as regras essenciais, como conferir o resultado e as perguntas em aberto. Não impor 17 seções nem repetir o mesmo conteúdo em contexto, necessidade, objetivo e resumo. Agrupe ou omita seções sem informação útil, preservando as decisões e exceções que mudam o entendimento.

Use parágrafos curtos e palavras comuns. Traduza expressões como “requisito não funcional”, “rastreabilidade”, “premissa” e “critério de aceite” em explicações do negócio, por exemplo “condições de funcionamento”, “de onde veio esta informação”, “o que estamos considerando” e “como saberemos que está correto”. Não simplificar removendo condições essenciais. Termos técnicos só entram se necessários à decisão, com explicação breve.

IDs, timestamps, classificação de requisitos, fontes detalhadas e fichas completas servem ao controle de análise; não precisam ser repetidos em cada item do documento do solicitante. Conserve esse vínculo em notas de trabalho separadas quando necessário, entregando-as apenas se solicitado ou se uma ambiguidade exigir evidência. Na devolutiva, mantenha referências curtas para que o solicitante possa apontar correções sem carregar metadados técnicos.

Não fixar limite artificial de páginas: adapte à complexidade, privilegiando uma leitura breve. Se o volume de regras indispensáveis tornar o documento extenso, organize uma síntese para validação e detalhes complementares claramente separados, em vez de despejar toda a análise no texto principal. Termine com perguntas objetivas e uma orientação simples sobre o que o solicitante deve confirmar ou corrigir. Nunca tratar silêncio como aprovação.

Apresente a devolutiva como **Levantamento de requisitos — versão para validação**, com fontes e situação de validação. Use linguagem compreensível ao cliente interno; explique termos técnicos relevantes. Não transformar a devolutiva em ata cronológica, TAP, arquitetura detalhada ou documentação técnica de implementação.

Use numeração e traços literais, sem emoji ou bullets gráficos, para facilitar copiar. Quando o usuário quiser copiar diretamente para Word/Lists, entregue o texto em bloco de texto simples, preservando numeração e hierarquia sem marcas de negrito. Não impor tabelas extensas; registre requisitos em fichas textuais quando forem mais fáceis de revisar.

Antes de entregar, confira: evidência ou marca de proposta para as afirmações; ausência de números/pessoas/prazos inventados; regras e exceções tratadas quando existentes; critérios verificáveis; perguntas sem resposta visíveis; escopo coerente; nenhuma aprovação inferida. Quando houver revisão do solicitante, atualize os itens afetados e registre o que mudou e o que foi efetivamente validado.

Prepare uma mensagem de encaminhamento apenas quando solicitada; não enviar mensagens, agendar reuniões, compartilhar ou modificar documentos externos por mera invocação da skill. Não substituir o documento modelo original do SharePoint. Triagem e TAP podem aproveitar o resultado, mas a autorização para preenchê-los ou enviá-los é distinta.
