# Estrutura e avaliação do modelo de requisitos

## Modelo inspecionado

Documento: [Modelo - Levantamento de Requisitos.docx](https://sedti.sharepoint.com/:w:/s/DOT_GNI-PRJGNIAutomaesGeral/IQCD-9He4Rh-S6ygUrAqjeMsARWhWYpO2FiqI7sYXO0G1YY?e=aRZUlL).

Leitura pelo Microsoft Edge em 02/11/2026. Uma página com 16 títulos, sem instruções detalhadas de preenchimento. Original preservado, sem edição.

O modelo é adequado como roteiro de descoberta inicial: contempla problema, necessidade, objetivo, escopo/exclusões, envolvidos, fontes, processos atual/futuro, requisitos, pendências, riscos, viabilidade e próximos passos. Esses títulos não garantem, por si só, uma especificação verificável. As fragilidades abaixo são ausências explícitas no modelo, não afirmação de falha no trabalho anteriormente feito pelo usuário.

Melhorias incorporadas: identificação de versão e validação; separação de relato/proposta/decisão; requisitos individualizados com origem e critérios de aceite; regras de negócio, exceções e requisitos de qualidade; prioridades não presumidas; registro de ambiguidades e revisão pelo solicitante. Usar de modo proporcional ao projeto, sem burocratizar toda demanda.

## Cabeçalho da devolutiva

Título: Levantamento de requisitos — versão para validação.
Identificação da demanda e versão local do documento.
Data da reunião e participantes: somente os fornecidos.
Data de elaboração, fontes e limitações da transcrição.
Situação: para validação; identificar aprovações parciais apenas se houver evidência.

## Seções preservadas e aprofundadas

As seções abaixo são um roteiro de cobertura da análise, não um formulário obrigatório de 17 partes para o cliente. Por preferência expressa do usuário, agrupe e sintetize na devolutiva. Linguagem acessível, leitura breve e facilidade de confirmação prevalecem sobre reproduzir os títulos. Fichas técnicas, IDs e evidências detalhadas podem permanecer em notas separadas; não alongar o documento principal com esses controles.

1. Nome preliminar do projeto
Preservar nome oficial existente; se novo, nome sugerido.

2. Contexto e problema identificado
Situação atual, impactos observados, motivação e evidências. Separar causa relatada de hipótese causal.

3. Necessidade apresentada
O que o solicitante precisa resolver; separar do pedido de uma ferramenta específica.

4. Objetivo da demanda
Resultado de negócio e medidas de sucesso conhecidas. Metas novas ficam como propostas.

5. Escopo inicial previsto
Entregas, usuários/processos atendidos e fronteiras discutidas. Diferenciar escopo relatado e proposto.

6. Fora de escopo neste momento
Exclusões expressas; propostas de exclusão separadas para validação.

7. Áreas, usuários e responsáveis envolvidos
Solicitante, dono do processo, usuários, validador e executores conhecidos. Não presumir que são a mesma pessoa ou atribuir poder decisório.

8. Fontes de informação
Transcrição, reunião, mensagens, arquivos e exemplos efetivamente fornecidos. Atribuir códigos para rastrear origem; indicar lacunas.

9. Processo atual resumido
Gatilho, atores, entradas, etapas/decisões, sistemas, saídas e exceções conhecidas; registrar desconhecidos.

10. Processo proposto resumido
Comportamento futuro discutido, mudanças e sugestões ainda não confirmadas. Descrever necessidade sem fixar tecnologia que não foi decidida.

11. Requisitos principais identificados
11.1 Requisitos funcionais.
11.2 Regras de negócio e decisões.
11.3 Requisitos de qualidade/não funcionais pertinentes.
11.4 Dados, integrações e permissões pertinentes.
11.5 Exceções e tratamento de falhas pertinentes.
11.6 Critérios de aceite vinculados aos requisitos.

Não preencher subcategorias com requisitos genéricos por obrigação de completar o roteiro. Se algo importante não tiver sido discutido, apontar como lacuna e pergunta.

Ficha textual recomendada para cada requisito:

```text
RF-001 - Título
Descrição - comportamento esperado, uma necessidade principal por item.
Origem - fonte e trecho/timestamp reais.
Situação - Relatado / Proposto para validação / Pendente de esclarecimento / Validado pelo solicitante.
Prioridade - informada pelo solicitante; se ausente, não definida.
Regra relacionada - RN-001, quando houver.
Critério de aceite CA-001 - condição, ação e resultado verificável.
Pendência relacionada - P-001, quando houver.
```

IDs sugeridos RF, RNF, RN, CA e P; preservar IDs em revisões. É permitido simplificar fichas para demandas pequenas, mantendo origem, situação e aceite compreensíveis. Critérios ainda não acordados são propostas, não declarações de validação.

12. Dependências e pendências
Preservar as classes do original: Pendências críticas; Pendências relevantes; Pendências complementares. Distinguir dependências externas. Para cada pergunta, registrar impacto e responsável conhecido, sem inventar prazo.

13. Riscos e pontos de atenção principais
Eventos incertos e consequências; ambiguidades ou conflitos relevantes. Não criar avaliação formal de risco sem método ou dados disponíveis.

14. Viabilidade inicial
Indícios e condições técnicas, operacionais e de acesso/dados; verificações necessárias. Não prometer viabilidade, esforço ou entrega sem investigação correspondente.

15. Próximos passos
Ações propostas, responsáveis e prazos confirmados ou a definir. Destacar o que precisa de decisão do solicitante.

16. Resumo executivo
Síntese curta da necessidade, resultado esperado, escopo, principais decisões e pendências. Evitar repetir todo o documento.

17. Validação do solicitante e histórico de revisão (acréscimo)
Versão submetida à revisão, pessoa que valida, data, itens confirmados, ajustes solicitados e itens ainda em aberto. Na primeira versão: validação pendente. Não apresentar campo vazio como assinatura ou aprovação. Alterações posteriores relevantes exigem revalidar os itens afetados.

## Fundamentação consultada

[NASA Software Engineering Handbook — SWE-055 Requirements Validation](https://swehb.nasa.gov/spaces/7150/pages/16449673/SWE-055%2B-%2BRequirements%2BValidation), consultado em 02/11/2026: validação com stakeholders para esclarecer necessidades e consistência; cenários adversos; revisão de testes e rastreabilidade; revalidação após mudanças. A estrutura acima é uma adaptação proporcional ao contexto do usuário. Não é certificação de conformidade com norma nem adoção dos processos formais da NASA.
