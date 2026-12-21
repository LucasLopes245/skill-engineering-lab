# TAP-projeto — inventário para refinamento da skill

Inspeção em 02/11/2026. Escopo: formulário renderizado e ramificações navegadas na prévia, sem alteração de configurações. Um TAP fictício foi enviado com autorização do usuário; o Lists confirmou “Sua resposta foi enviada!”. As decisões posteriores do usuário foram incorporadas ao SKILL.md e prevalecem sobre as pendências históricas abaixo.

## Endereços

- [Link fornecido pelo usuário](https://sedti.sharepoint.com/:l:/s/gpq/JACWnea18Jr-Qpe-jdsBblq4AR8gPgtvnv4PxaMo7OoLALI?nav=ZTkzZDVjMTYtYzZhYS00ZWRjLThmYWQtYTU5ZTY0YzIzYmY5).
- [Prévia inspecionada, já aberta no navegador](https://sedti.sharepoint.com/sites/gpq/_layouts/15/listforms.aspx?cid=YjVlNjlkOTYtOWFmMC00MmZlLTk3YmUtOGRkYjAxNmU1YWI4&nav=ZTkzZDVjMTYtYzZhYS00ZWRjLThmYWQtYTU5ZTY0YzIzYmY5&preview=true).
- Título: Termo de Abertura de Projeto - TAP.

## Regra essencial de continuidade

**Triagem deve selecionar o registro existente cujo nome é exatamente o Nome do Projeto definido na triagem.** O campo é uma consulta com opções, não um campo livre para redigir um novo título. No teste, a interface registrou `152;#TESTE — Triagem de projetos — excluir após validação`, confirmando a associação a um item específico. O ID 152 pertence exclusivamente ao teste, não é padrão reutilizável.

Se o nome não estiver disponível, não escolher projeto semelhante, não recriar triagem e não mudar o nome silenciosamente. Investigar disponibilidade do registro; se houver nomes iguais, confirmar o item correto. Centro de custo e outros campos não se preencheram automaticamente ao selecionar o teste; continuidade não significa cópia automática de todos os dados.

## Campos comuns, na ordem da interface

Obrigatoriedade abaixo é a sinalizada por asterisco/descrição acessível na prévia. “Não” não significa irrelevante para um TAP bem preenchido.

| Nº | Rótulo literal | Tipo visível | Obrigatório | Conteúdo e orientação |
|---|---|---|---|---|
| 1 | Triagem | Consulta a registros existentes | Sim | Selecionar o nome exato do projeto da triagem; catálogo dinâmico. |
| 2 | Responsável | Seletor de pessoa | Sim | Buscar e selecionar identidade do diretório. Não presumir equivalência com solicitante da triagem. |
| 3 | Area Solicitante | Consulta por sigla | Não | 44 opções, listadas abaixo. |
| 4 | Area executora | Consulta por sigla | Não | As mesmas 44 opções observadas, listadas abaixo. |
| 5 | Centro de Custo | Consulta | Não | 135 opções exibidas; Livre1 confirmado e selecionado no teste. Catálogo dinâmico; referência inicial em triagem-projetos-centros-custo.txt. Não assumir centro fixo. |
| 6 | Patrocinador | Seletor de pessoa | Não | Resolver identidade no diretório; não confundir com responsável. |
| 7 | Partes interessadas do PRJ | Texto de várias linhas | Sim | “Defina nomes, responsabilidades e nível de autoridade das principais partes interessadas do projeto”. |
| 8 | Equipe do PRJ | Seletor de pessoas, múltipla seleção confirmada pelo usuário | Sim | “Equipe Responsável por executar o projeto, incluindo gerente do projeto”. Quantidade máxima não verificada. |
| 9 | Justificativa do PRJ | Texto de várias linhas | Sim | “Descreva a situação atual e o que motivou a realização do projeto”. |
| 10 | Objetivos SMART e Critérios de sucesso | Texto de várias linhas | Não | Benefícios/resultados, metas mensuráveis e critérios de sucesso. SMART do formulário: Specific = Específico; Measurable = Mensurável; Assignable = Responsável; Realistic = Realista; Time-related = Temporal. Não substituir silenciosamente por outra expansão do acrônimo. |
| 11 | Escopo do Projeto | Texto de várias linhas | Não | Entregas, atividades e limites do trabalho. Valor observado inicialmente: “Não Informado”. |
| 12 | Não escopo | Texto de várias linhas | Não | Exclusões e limites para evitar expectativas indevidas. Valor observado inicialmente: “Não Informado”. |
| 13 | Estrutura Analítica do Projeto – Fases e Principais Entregas | Texto de várias linhas | Não | Versão inicial da EAP com fases e principais entregas. |
| 14 | Principais Requisitos do projeto | Texto de várias linhas | Não | Principais requisitos dos produtos/entregas identificados na EAP. |
| 15 | Restrições | Texto de várias linhas | Não | Limitações reais de orçamento, recursos, tempo de alocação etc.; exemplo do formulário: orçamento de R$ 200.000,00. O exemplo não é valor padrão. |
| 16 | Premissas | Texto de várias linhas | Não | Fatores considerados verdadeiros para planejar, sem prova. Exemplo do formulário: disponibilidade de 50% do tempo do cliente nos testes. O exemplo não é pressuposto autorizado. |
| 17 | Riscos | Texto de várias linhas | Não | Condições incertas, positivas ou negativas; ameaças, oportunidades e respostas. |
| 18 | Escala de Riscos | Escolha | Não | Baixo; Moderado; Alto. |
| 19 | Marcos | Texto de várias linhas | Não | Pontos-chave de progresso, término de fase ou entrega relevante; não confundir com tarefas. |
| 20 | Projeto contrato ou Matriz | Escolha que altera a ramificação | Não | Contrato; Matriz. Estava em Matriz ao iniciar a inspeção; não foi confirmado se é padrão do formulário ou seleção anterior do usuário. |

## Depois de Contrato/Matriz

| Rótulo literal | Tipo | Obrigatório visível | Exibição / orientação |
|---|---|---|---|
| Numero da OS | Texto de uma linha | Não | Apenas Contrato. “Numero da ordem de serviço que representa esse projeto”. |
| Profissional do contrato | Escolha | Não | Apenas Contrato. Laire; Sarah; Bruna; Josilene; Daniel. É uma escolha nominal fixa na interface, não o seletor de diretório. |
| Data de Inicio previsto | Data | Não | Tanto Contrato quanto Matriz. Data planejada de início; não aplicar automaticamente a regra de data atual da triagem. |
| Data de conclusão prevista | Data | Não | Tanto Contrato quanto Matriz. Não inventar prazo para completar SMART. |
| Possui Orçamento | Escolha | Não | Sim; Não. Nas duas ramificações. |
| Descrição do Orçamento | Texto de várias linhas | Não | Ao escolher orçamento Sim. Valor inicial observado “0”. Descrição de estimativa preliminar de custos ou fluxo de caixa, entradas/saídas e base financeira. Não é um campo monetário numérico na interface. |
| PR - Referencia a politica de Reconhecimento interno | Escolha | Não | Sim; Não. Aparece após responder Possui Orçamento, inclusive quando a resposta é Não. |
| PR - Elegiveis a premiação | Seletor de pessoas | Não | Com política de reconhecimento Sim. Ajuda: “Colaborador Elegível para ser premiado.” Não determinar elegibilidade por inferência. |
| PR - Descrição de critérios Especificos de desempenho | Texto de várias linhas | Não | Com política de reconhecimento Sim. |
| PR - Indicadores de acompanhamento | Texto de várias linhas | Não | Com política de reconhecimento Sim. |
| PR - Valor da Premiação | Texto de várias linhas | Não | Com política de reconhecimento Sim. Não é campo monetário numérico na interface. |
| PR - Aprovação expressa do diretor Responsável | Escolha | Não | Sim; Não. Com política de reconhecimento Sim. Ajuda: “Anexar imagem ou documento que formalizou essa decisão”. Não preencher Sim sem comprovação real. |
| Anexos | Adicionar anexos | Não | Observado depois de aprovação expressa Sim e também depois de política de reconhecimento Não. Não foi certificada a expressão completa da regra de exibição; verificar a interface do caminho escolhido. Nenhum anexo enviado. |

Total de rótulos distintos inventariados: 33, incluindo Anexos. Não estão todos visíveis simultaneamente.

## Opções das áreas

Area Solicitante e Area executora exibiram, na mesma ordem:

ASJ; CCC; CCO; CEO; CSO; DAD; DAF; DCO; DCQ; DCT; DEC; DGC; DGN; DGP; DLIC; DMK; DOT; DPC; DPE; DPF; DPG; DPQ; DPT; DPV; DRC; DRS; DTD; DTI; DTP; DTT; DVG; DVP; GCO; GCT; GEA; GEC; GEF; GEN; GGC; GMK; GNI; GPX; GRH; GTI.

Não foi identificado na interface o significado completo dessas siglas. Não inventar expansão. São consultas; opções podem mudar.

## Fluxo condicional observado

1. Contrato: mantém campos comuns e adiciona Numero da OS e Profissional do contrato antes de datas e orçamento.
2. Matriz: mantém os mesmos campos comuns e segue diretamente para datas e orçamento.
3. Possui Orçamento = Sim: mostra Descrição do Orçamento e referência à política de reconhecimento.
4. Possui Orçamento = Não: não mostra Descrição do Orçamento; mostra referência à política de reconhecimento.
5. Política de reconhecimento = Sim: mostra os cinco campos PR (elegíveis, critérios, indicadores, valor e aprovação).
6. Política de reconhecimento = Não: oculta os cinco campos PR e mostra Anexos.
7. Aprovação expressa = Sim: mostra Anexos. A alternativa Não existe, mas seu efeito visual não foi exercitado.

Ao alternar Contrato/Matriz, os campos posteriores foram recriados e escolhas de orçamento/reconhecimento voltaram a vazias. Ao mudar orçamento, a escolha de reconhecimento também voltou a vazia. Portanto, definir a ramificação antes de preencher os campos dependentes e conferir novamente depois de qualquer mudança.

O editor das regras não foi acessado. Dependências adicionais baseadas em textos, datas, áreas, risco ou pessoas não foram exaustivamente exercitadas. Limites, extensões/tamanho de anexos, validações de servidor e seleção múltipla das consultas não foram certificados.

## Teste autorizado executado

- Triagem selecionada: TESTE — Triagem de projetos — excluir após validação (item da triagem 152).
- Responsável e Equipe do PRJ: Thiago Aguiar de Oliveira, conforme confirmação expressa do usuário.
- Centro de custo: Livre1, reaproveitado do teste da triagem.
- Tipo: Contrato.
- Partes interessadas: Thiago como responsável pela conferência e integrante da equipe do TAP fictício, sem atribuição de autoridade sobre projetos reais.
- Justificativa: validar a continuidade triagem/TAP com o registro fictício, sem execução de projeto real.
- Orçamento e política de reconhecimento: Não, para o teste sem compromisso financeiro ou premiação.
- Áreas, patrocinador, OS, profissional do contrato, datas e demais campos opcionais ficaram vazios; Escopo e Não escopo mantiveram o valor observado “Não Informado”.
- Envio único. Confirmação visível: “Obrigado — Sua resposta foi enviada!”. O ID do TAP criado não foi obtido. Registro não excluído.

## Definições a refinar com o usuário antes da skill definitiva

- Quem costuma ser Responsável, Equipe e Patrocinador; quando reaproveitar ou confirmar esses nomes. Não transformar os nomes do teste em padrão.
- Mapeamento das siglas de Area Solicitante e Area executora e quando reaproveitar o centro de custo da triagem.
- Nível de elaboração desejado para justificativa, SMART, escopo/não escopo, EAP, requisitos, restrições, premissas, riscos e marcos, a partir de um contexto único.
- Tratamento de informações desconhecidas: pendência, campo vazio ou texto explicitamente provisório. Não assumir “Não Informado” como preferência do usuário só porque apareceu na interface.
- Datas previstas, número da OS e profissional do contrato: quando são conhecidos e quem confirma. Nenhum padrão definido.
- Orçamento, política de reconhecimento, premiação e comprovação de aprovação: decisões a confirmar, sem assumir padrões reais a partir do teste.
- Pedido de preparar/preencher/enviar e continuidade com a skill triagem-projetos. A regra firme já definida é preservar o registro e o nome exatos da triagem.
