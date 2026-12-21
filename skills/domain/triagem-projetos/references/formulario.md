# Inventário do formulário — triagem-projetos

Inspeção em 02/11/2026. Nenhum formulário enviado, registro gravado ou configuração salva. O seletor Contrato/Matriz foi alternado apenas na prévia para inspecionar as ramificações e deixado em Matriz, valor observado após a intervenção do usuário. Os demais campos permaneceram vazios.

## Fonte e escopo

- Formulário: **Triagem de Proposta de Projeto**.
- [Link inspecionado](https://sedti.sharepoint.com/sites/gpq/_layouts/15/listforms.aspx?cid=ZmQwMDkwMzktZDhjNS00MzI5LTg5MDMtNTM1ZGI1ZTQwMWNh&nav=M2E0OGQ4NjEtMDc0Ny00Y2Q0LWEwNzUtY2RmMTkzY2E5MWQz&preview=true).
- Lista: **Triagem de projeto**, site `/sites/gpq`, identificador `fd009039-d8c5-4329-8903-535db5e401ca`.
- O link inclui `preview=true`; as constatações se referem à versão exibida nesse endereço.
- Descrição literal: “O Formulário de Triagem de Proposta de Projeto tem como objetivo filtrar as propostas de acordo com o Alinhamento estratégico da empresa.”
- Evidências: formulário renderizado, listas de opções abertas sem seleção, tabela de colunas das configurações da lista e página de validação geral.

## Perguntas comuns, na ordem exibida

| Ordem | Chave sugerida para a skill | Rótulo literal | Tipo observado | Obrigatório no formulário | Respostas e orientação |
|---|---|---|---|---|---|
| 1 | nome_projeto | Nome do Projeto | Texto de uma linha | Não (`aria-required=false`) | Resposta aberta; placeholder “Insira o valor aqui”. |
| 2 | data_solicitacao | Data | Seletor de data; coluna Data e Hora na lista | Não sinalizado como obrigatório | Ajuda: “Data da solicitação da proposta”. Placeholder visual “Inserir uma data”. Formato, horário e limites não confirmados. |
| 3 | centro_custo | Centro de Custo | Consulta (lookup), apresentada como caixa de combinação | Não sinalizado como obrigatório | 135 opções renderizadas; catálogo integral em `triagem-projetos-centros-custo.txt`. Não é uma lista de escolhas estática. |
| 4 | objetivo_geral | Objetivo Geral | Texto de várias linhas | **Sim** (`*` e `aria-required=true`) | Ajuda: “Objetivo geral do projeto”. Placeholder “Insira o valor aqui”. |
| 5 | solicitante | Nome do solicitante | Pessoa ou Grupo, com busca por nome ou e-mail | Não sinalizado como obrigatório | Placeholder “Inserir um nome ou um e-mail”. Diretório dinâmico; não possui catálogo fixo exibido. Grupos permitidos e multiplicidade não confirmados. |
| 6 | status_projeto | Status do projeto | Escolha apresentada em caixa de combinação | **Sim** (`*` e descrição acessível) | **Aprovado; Reprovado; Em analise; Backlog**. Ajuda: “Campo que verifica a fase do projeto”. |
| 7 | destino_projeto | Projeto para contrato ou Matriz | Escolha apresentada em caixa de combinação | **Sim** (`*` e descrição acessível) | **Contrato; Matriz**. |

As chaves sugeridas são locais, não nomes internos confirmados do SharePoint. “Status do projeto” tem controle DOM `displayView-displayDiv-field_6`; a lista de configurações apresenta uma coluna “Status da triagem”. Esse vínculo não foi confirmado e não deve ser usado automaticamente em integrações. O controle “Projeto para contrato ou Matriz” apresenta `displayView-displayDiv-ProjetoparacontratoouMatriz`; IDs DOM não substituem confirmação do esquema de integração.

## Avaliação adicional — somente Matriz

Ao selecionar **Matriz**, aparecem os 11 campos abaixo, nesta ordem. Todos são colunas **Número**, apresentados como entrada de texto numérico com placeholder “Inserir um número”, e todos têm `*` e `aria-required=true`. As escalas são orientações textuais: não são menus de alternativas. Os controles não expõem atributos HTML `min`, `max` ou `step`; a escala descrita de 0 a 5 não foi testada como restrição de servidor.

| Ordem geral | Chave sugerida | Rótulo literal | Escala de resposta descrita |
|---|---|---|---|
| 8 | alinhamento_estrategico | Alinhamento estratégico | 5 = Relacionado com mais de um objetivo estratégico; 4 = Relacionado com um objetivo estratégico; 3 = Relacionado com mais de uma iniciativa estratégica; 2 = Relacionado com uma iniciativa estratégica; 1 = Contribui para alguma iniciativa ou projeto estratégico em algum grau; 0 = Não está relacionado a nenhuma iniciativa ou projeto estratégico. |
| 9 | beneficio_financeiro | Benefício e valor agregado Financeiro | 5 = Muito alto; 4 = Alto; 3 = Médio; 2 = Baixo; 1 = Muito baixo; 0 = Nenhum benefício. |
| 10 | beneficio_operacional | Benefício e valor agregado Operacional | 5 = Muito alto; 4 = Alto; 3 = Médio; 2 = Baixo; 1 = Muito baixo; 0 = Nenhum benefício. |
| 11 | beneficio_reputacional | Benefício e valor agregado Reputacional | 5 = Muito alto; 4 = Alto; 3 = Médio; 2 = Baixo; 1 = Muito baixo; 0 = Nenhum benefício. |
| 12 | prazo_implantacao | Prazo de implantação | 5 = Até 3 meses; 4 = De 3 á 6 meses; 3 = De 6 á 9 meses; 2 = De 9 até 12 meses; 1 = De 12 á 18 meses; 0 = Acima de 18 meses. |
| 13 | complexidade | Complexidade | 5 = Acima de 3 departamentos; 4 = Mais de 2 departamentos + cliente + terceirizado; 3 = Mais de 2 departamentos e/ou cliente; 2 = Até 2 departamentos + cliente + terceirizado; 1 = 2 departamentos e/ou cliente; 0 = 1 departamento e/ou cliente. |
| 14 | risco_financeiro | Risco Financeiro para o negócio | 5 = Muito alto; 4 = Alto; 3 = Médio; 2 = Baixo; 1 = Muito baixo; 0 = Nenhum Risco. |
| 15 | risco_operacional | Risco Operacional para o negócio | 5 = Muito alto; 4 = Alto; 3 = Médio; 2 = Baixo; 1 = Muito baixo; 0 = Nenhum Risco. |
| 16 | risco_reputacional | Risco Reputacional para negócio | 5 = Muito alto; 4 = Alto; 3 = Médio; 2 = Baixo; 1 = Muito baixo; 0 = Nenhum Risco. |
| 17 | custo_operacional | Custo operacional | 5 = Até 20 mil reais; 4 = De 20 até 50 mil reais; 3 = De 50 mil até 80mil reais; 2 = De 80 mil até 100 mil reais; 1 = De 100 mil até 140 mil reais; 0 = Acima140 mil reais. |
| 18 | valor_receita | Valor receita | 5 = Acima de 200 mil reais; 4 = De 150 até 200 mil reais; 3 = De 100 até 150 mil reais; 2 = De 50 até 100 mil reais; 1 = De 30 até 50 mil reais; 0 = Abaixo de 30 mil reais. |

As descrições acima preservam as palavras e os intervalos da interface; separadores decorativos foram simplificados. As faixas têm fronteiras sobrepostas ou pouco claras (por exemplo, 3 meses, 20 mil e 200 mil). Não inventar critérios de desempate.

## Valores iniciais, validações e regras condicionais

- Na observação inicial, os sete campos estavam vazios. As duas escolhas obrigatórias exibiam “Nenhuma opção selecionada” e “—”. A marca de foco/seleção do primeiro item ao abrir o menu não representa valor preenchido no campo.
- Status do projeto e Projeto para contrato ou Matriz já exibiam “Você não pode deixar isso em branco.” ao iniciar a inspeção. A mensagem não foi provocada por envio nesta sessão.
- Objetivo Geral é obrigatório, mas não havia mensagem de erro visível para ele.
- Nenhum atributo HTML `maxlength` estava presente nos controles de Nome do Projeto e Objetivo Geral. Isso não comprova ausência de limite no SharePoint.
- **Validação geral da lista:** campos “Fórmula” e “Mensagem do Usuário” estavam vazios. Não foi encontrada fórmula global nessa página.
- **Regra condicional confirmada na prévia, também descrita pelo usuário:** `destino_projeto = Contrato` exibe apenas os sete campos comuns, seguidos de Enviar; `destino_projeto = Matriz` exibe os sete campos comuns mais os 11 itens de avaliação, seguidos de Enviar. Sem escolha, apenas os sete campos comuns estavam visíveis. Total: Contrato = 7 campos, 3 obrigatórios visíveis; Matriz = 18 campos, 14 obrigatórios visíveis. “Encerra” significa fim das perguntas, não envio automático.
- Os 11 campos surgem juntos para Matriz. Não foram preenchidas notas para testar eventuais ramificações adicionais dependentes delas; não houve acesso conclusivo ao editor de regras.
- Não foi confirmada dependência entre Centro de Custo e Contrato/Matriz. A presença dos dois campos não demonstra filtragem entre eles.
- Validações específicas por coluna, limites de data, seleção múltipla e eventuais fluxos executados após envio não foram confirmados. Nenhum envio foi feito para testá-los.

## Catálogo de Centro de Custo

O arquivo complementar preserva as 135 opções na ordem retornada pelo menu aberto. Inclui versões em maiúsculas e em capitalização normal, grafias como “GOVERNAÇA”, “FINANCERIA”, “Recutamento”, “Backofice” e “Desenvlvimento”, além de “livre” e “Livre1”. Não corrigir, mesclar ou excluir automaticamente.

Para o contexto Sebrae Mato Grosso, a opção literal encontrada foi **CEO DRC GEC DEC DADOS Sebrae MT 0474/2023**. Não a escolher automaticamente: confirmar o centro aplicável a cada proposta. O catálogo é uma fotografia da consulta e deve ser revalidado antes de uso operacional.

## Orientações para incorporar à skill

1. Coletar os sete campos comuns preservando os rótulos e as opções literais; se Matriz, incluir os 11 itens adicionais obrigatórios.
2. Distinguir obrigatoriedade real do formulário de informações adicionais solicitadas pela conversa. Nome, data, centro e solicitante não estão sinalizados como obrigatórios nessa versão.
3. Por instrução posterior expressa do usuário, usar **Aprovado** como status padrão, salvo orientação diferente para o projeto. Esse padrão de preenchimento não comprova decisão formal de um gestor.
4. Resolver Centro de Custo contra o catálogo vigente; confirmar ambiguidades sem normalizar nomes silenciosamente.
5. Tratar Nome do solicitante como identidade a resolver no diretório, sem inventar e-mail ou lista de pessoas.
6. Preparar uma síntese revisável e indicar ausências. Este inventário não autoriza envio nem gravação em Lists.
7. Registrar `regras_condicionais.contrato_matriz = confirmada_na_previa`. Manter outras regras como não verificadas, sem presumir sua existência ou ausência.
8. **Preferência expressa do usuário:** quando for Matriz, elaborar a avaliação de forma genérica e prática, sem aprofundamento crítico do alinhamento estratégico. Usar o contexto já disponível e apresentar uma proposta simples de notas. Não converter essa preferência em nota fixa universal: nenhuma nota padrão foi definida pelo usuário. Separar estimativas de fatos, sem inventar receita, custo, prazo ou relação estratégica. Informações ausentes podem permanecer como estimativa a validar na proposta revisável.

## Colunas da lista que não são perguntas visíveis nesta versão

A lista contém outras colunas, incluindo Cliente, Status da triagem, Esforço geral, PONTUAÇÃO TOTAL, TOTAL PONTUAÇÃO, Avaliado pelo PMO, Avaliado pelo Comitê, Tipo de demanda, Categoria do Projeto e PRJ ou Demanda. Não promover essas colunas a perguntas obrigatórias da triagem com base apenas na existência delas na lista. A fórmula de TOTAL PONTUAÇÃO e os critérios de aprovação não foram inspecionados. Os 11 itens da avaliação Matriz estão inventariados acima, com suas escalas; não se deve deduzir que a soma simples seja o resultado final, nem que todas as notas tenham o mesmo peso.

## Pendências para cobertura completa

- Caso necessário para automatização completa, confirmar no editor se existem regras adicionais além de Contrato/Matriz, inclusive dependentes das notas.
- Confirmar nomes internos e mapeamento dos rótulos customizados antes de implementar gravação por API.
- Confirmar cardinalidade e restrições do seletor de pessoas e da consulta de Centro de Custo.
- Confirmar validações específicas por coluna e formato de data, caso a skill venha a preencher o formulário.

O inventário cobre os campos e opções renderizados nos estados vazio, Contrato e Matriz inspecionados; não constitui certificação de ausência de outras regras de servidor.
