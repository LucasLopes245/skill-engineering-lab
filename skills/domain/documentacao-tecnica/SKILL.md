---
name: documentacao-tecnica
description: Documentar soluções de automação, aplicativos, dashboards e análises estatísticas da Qualificar TI a partir de fontes indicadas pelo usuário, preenchendo o modelo Word institucional de 12 tópicos com implementação, variáveis, dados, operação e manutenção. Avaliar BPMN e produzir o diagrama quando aplicável.
---

# Documentação técnica

Produza um Word preenchido a partir de `assets/Documentacao_Tecnica_Modelo.docx`. O modelo é a autoridade de layout: logo Qualificar, capa central com título, nome e tipo da solução, cores, identificação, sumário e rodapé. Preserve o original e trabalhe em cópia. Os exemplos reais que originaram o modelo não são fatos reutilizáveis de novos projetos.

## Escopo e fontes

O objetivo é permitir que outro integrante compreenda o processo, localize os componentes, reproduza/configure a solução e assuma operação e manutenção. O núcleo contém 12 tópicos comuns; o detalhamento muda conforme automação, aplicativo, dashboard ou análise estatística. Não limitar a skill ao Power Automate ou ao SharePoint.

Comece pelo contexto e por uma ou várias fontes que o usuário indicar: Microsoft Lists, definições/exportações de fluxos, aplicativo, código, banco, modelo semântico, relatório, consultas, notebooks, arquivos ou documentos. Identifique solução, tipo, versão, responsáveis e localização. Aproveite triagem, TAP e requisitos quando fornecidos, preservando nome e vínculos existentes. Não exigir que o usuário digite informações que podem ser lidas nas fontes acessíveis.

Inventarie fontes e associe cada uma ao que permite verificar. Navegue pelos componentes necessários, com as ferramentas disponíveis e acessos autorizados. Documento, transcrição ou descrição do usuário é evidência de relato, não comprovação da implementação. Registre versão/data e diferencie observado na configuração, relatado, inferido e pendente. Não execute automações, altere dados, configurações, acessos ou publique componentes apenas para documentar. Testes com efeitos exigem autorização própria; inspeção estática não prova execução bem-sucedida.

Quando o acesso falhar ou uma fonte faltar, preserve o levantamento, registre o tópico afetado e peça a informação indispensável. Não inventar expressões, parâmetros, controles de segurança, prazos, resultados de teste ou funcionalidades. Se duas fontes divergirem, indique a divergência sem escolher silenciosamente uma como verdadeira.

## Atualizações e referências

Quando o usuário pedir atualização de uma documentação existente, identifique o arquivo/documento vigente e compare-o com a versão atual da solução. Antes de concluir o escopo, confirme com o usuário quais componentes devem ser revisitados — por exemplo, fluxos, aplicativos, soluções exportadas, listas, consultas, modelos, relatórios ou código — e quais documentos, transcrições ou evidências ainda não foram anexados ou não estão acessíveis. Peça referências específicas que possam esclarecer a mudança; não suponha que o material da documentação anterior ainda descreve a implementação atual. Se o pedido já indicar claramente as fontes e o escopo, não repetir perguntas respondidas: inspecione o que estiver acessível e pergunte apenas pelo que faltar.

Em cada atualização, atualize a versão do documento e a data de revisão. Preserve o histórico e registre, em uma entrada nova, versão, data, autor confirmado e resumo da alteração. Use `0.x` enquanto a documentação estiver em minuta; na primeira versão completa, use `1.0.0`. Depois, use `major.minor.patch`: some 1 ao patch para correções sem mudança de comportamento/escopo; some 1 ao minor e zere o patch para novas capacidades ou mudanças compatíveis; some 1 ao major e zere minor e patch para mudança ampla de processo, arquitetura ou contrato de uso. Se o arquivo anterior não trouxer uma versão legível, informe a versão-base adotada na nova entrada do histórico; não invente histórico anterior.

## Processo e BPMN

Avalie explicitamente se BPMN é aplicável. Em automação sobre um processo de negócio com atividades, participantes e decisões, documente minimamente início, atores, etapas, decisões, entradas, saídas e exceções. Se esse processo ainda não estiver documentado, primeiro produza uma descrição proposta com base nas fontes e obtenha validação do responsável. Não concluir a documentação como completa nem prosseguir para implementação dependente dessa definição sem a base validada; registrar fatos técnicos já encontrados é permitido.

Se BPMN for aplicável, produza e insira diagrama legível no Word, com legenda, identificação e referência ao arquivo editável `.bpmn` que acompanha a entrega. Use eventos, tarefas, gateways, raias/pools e fluxos coerentes com responsabilidades e comportamento comprovados. Não desenhar ramificações como automações independentes quando forem caminhos do mesmo fluxo. Não incluir etapas presumidas para fechar o desenho. Assinale lacunas relevantes e evite uma figura única ilegível: detalhe subprocessos quando necessário.

Se não for aplicável, justifique brevemente no tópico de processo e utilize representação adequada quando útil: fluxo de dados, arquitetura, navegação de telas, relacionamentos ou pipeline analítico. BPMN não é substituto do detalhamento técnico.

## Preenchimento dos 12 tópicos

Consulte `references/preenchimento.md` para o mapeamento por tipo de projeto. Todos os tópicos devem ser conferidos; informação ausente é pendência e não aplicabilidade precisa de justificativa. Não deixar instruções de preenchimento e placeholders no documento apresentado como final. Documento ainda incompleto permanece como minuta, sem alegar aprovação.

1. Identificação e controle.
2. Processo atendido e limites.
3. Arquitetura e componentes.
4. Dados variáveis e configurações.
5. Implementação detalhada.
6. Regras e estados.
7. Acessos e conexões.
8. Operação e tratamento de falhas.
9. Implantação e recuperação.
10. Testes e evidências.
11. Manutenção e continuidade.
12. Fontes e pendências.

No passo a passo, repetir por componente: nome técnico e localização, finalidade, gatilho/entrada, sequência, condições/limiares exatos, transformações, variáveis/expressões relevantes, saída, efeitos persistidos e falhas. Registrar como foi construído e por que decisões importantes foram tomadas, sem exigir cronologia de cada clique. Nomes técnicos devem permitir localizar o elemento; traduza a explicação, não renomeie o componente.

Para variáveis/parâmetros: nome, tipo, origem, valor inicial não sensível, uso, escopo e local de configuração. Diferencie campos persistidos, variáveis transitórias, parâmetros de ambiente e métricas. Para estruturas: tipos, chaves, relacionamentos, filtros, qualidade e atualização conforme pertinente. Referencie código completo em vez de colar grandes blocos sem explicação.

## Documento e validação

Produza texto técnico preciso e organizado, com introdução acessível e detalhe suficiente para manutenção. A preferência por devolutiva curta da skill de requisitos não limita o detalhamento desta documentação. Evite repetir justificativa/TAP ou inserir alinhamento estratégico sem fonte. Use diagramas e tabelas quando facilitarem a consulta; prints complementam texto e não substituem lógica, nomes e condições.

O Word final deve ser uma documentação da solução real, não parecer um formulário-modelo. Remova todos os textos instrutivos e explicativos destinados a quem preenche o modelo, inclusive frases como “modelo preenchível”, “substitua os campos”, orientações de ampliação de tabelas, descrições sobre o que cada tópico deveria conter e placeholders entre colchetes. Sob cada título, escreva o conteúdo apurado para aquela solução. Mantenha somente títulos, rótulos e notas que ajudem o leitor a entender a solução documentada. Para dado ausente, registre uma pendência específica; para item não aplicável, indique isso com justificativa breve. Não deixe instruções de preenchimento nem explicações genéricas do tópico no documento apresentado como final.

O modelo usa controles de conteúdo com tags para capa, metadados e campos do corpo. Preencha preservando estilos; expanda parágrafos e tabelas de acordo com a necessidade. Campos de nome no cabeçalho devem acompanhar a capa. Não manter nome de solução anterior ou instrução de publicação de outra tecnologia. Atualize o sumário e confira paginação, legenda, cabeçalhos e rodapés. Não registrar credenciais, tokens ou conteúdo pessoal desnecessário; indicar onde os segredos são administrados sem copiar seus valores.

Para gerar/editar o arquivo, use o fluxo de documentos disponível no ambiente, incluindo revisão visual de todas as páginas. Verificação estrutural não substitui essa revisão. Se a renderização estiver indisponível, relate a limitação e não declare o layout aprovado. Não substituir documentos do SharePoint nem enviar a terceiros sem pedido. Entregue Word e os arquivos editáveis dos diagramas produzidos; mantenha imagens/PDFs de conferência como intermediários, salvo solicitação.

Antes de finalizar: conferir cobertura dos 12 tópicos; evidências; escopo e término real do processo; correspondência diagrama/texto; valores e condições; falhas e reprocessamento; reprodução/implantação; testes executados versus apenas propostos; segredos ausentes; pendências visíveis; status e revisão corretos. Autoria, aprovação e conformidade institucional só podem ser declaradas quando confirmadas.
