# Guia de consumo do modelo

Modelo visual aprovado: Documentacao_Modelo.docx, [referência original](https://sedti.sharepoint.com/:w:/s/DOT_GNI-PRJGNIAutomaesGeral/IQAkhtLAoCEwRIsJjQlaAIHdAaRmjDbM8VoCKbWRRafb9pc?e=5GHV2K). O documento de pagamento revisado foi usado como referência de organização de processo/evidências, não como padrão universal de campos ou de negócio.

## Adaptação dos tópicos por solução

| Tópico | Automação | Aplicativo | Dashboard | Análise estatística |
|---|---|---|---|---|
| 1 Identificação | Fluxos, versão, dono e ambiente | Aplicação e versão | Relatório/modelo/workspace | Estudo, dados e versão de código |
| 2 Processo | Atores, gatilhos e resultado final | Jornada e operação atendida | Perguntas de negócio e consumo | Pergunta analítica, população e limites |
| 3 Arquitetura | Orquestração, conectores, serviços | Telas, camadas, serviços | Fontes, ETL, modelo, visualização | Pipeline, ferramentas e dependências |
| 4 Dados e variáveis | Entradas, listas, estados e parâmetros | Entidades, campos e variáveis | Granularidade, chaves, relações, medidas e calendário | Dicionário, filtros, amostra, ausências, transformações e parâmetros |
| 5 Implementação | Ações e condições por fluxo | Navegação, eventos, validações e persistência | Consultas, transformações, fórmulas, filtros e interações | Preparação, método, modelos, hipóteses, sementes e execução |
| 6 Regras | Decisões e transições | Regras, permissões funcionais e validações | Definição das métricas e filtros | Critérios analíticos, exclusões e interpretação |
| 7 Acesso | Contas/conexões e escopos | Perfis de usuário e serviço | Compartilhamento, segurança por linha e fontes | Acesso às bases e tratamento de dados |
| 8 Operação | Execução, logs, falhas e retomada | Uso, observabilidade e recuperação | Atualização, gateway, falhas e reconciliação | Reexecução, verificações e erros conhecidos |
| 9 Implantação | Exportação/importação e configuração | Publicação e dependências | Publicação e parâmetros de conexão | Ambiente reproduzível, dependências e restauração dos artefatos |
| 10 Testes | Caminhos normais, exceções e duplicidade | Funcionalidade, acesso e persistência | Métricas, totais, filtros, acesso e refresh | Pressupostos, validação, sensibilidade e limites metodológicos |
| 11 Continuidade | Pontos manuais, limites e suporte | Manutenção e evolução | Mudanças de esquema/métricas e responsáveis | Atualização de dados/métodos e cuidados de reprodução |
| 12 Evidência | Configuração e fontes consultadas | Código e configurações | Modelo, consultas e medidas | Dados, código, resultados e referências metodológicas |

A tabela orienta investigação, não autoriza afirmar que cada recurso existe. Por exemplo, não inventar gateway, seed, RLS ou automação de rollback só porque o tipo de projeto pode utilizá-los.

## Tags principais do Word

Capa: nome_solucao, tipo_solucao, versao, data_criacao, autor, status, ambiente.
Corpo: identificacao, historico, processo, bpmn, arquitetura, dependencias, dados, variaveis, implementacao, logica, regras, estados, acessos, conexoes, operacao, falhas, implantacao, recuperacao, testes, limites_testes, manutencao, continuidade, fontes e pendencias.
As tabelas de exemplo têm tags parametros_1 a parametros_3 e cenarios_1 a cenarios_3; expandir linhas conforme necessário, atribuindo tags únicas se mantidas. O sumário é um campo TOC. Atualizar após completar os títulos e a paginação; não fornecer cache antigo como página correta.

## Evidências e cobertura

Para cada fonte: identificação/localização, versão/data inspecionada, conteúdo coberto e limite de acesso. Priorizar configuração/código para descrever implementação, decisão validada para política de negócio e teste registrado para alegar comportamento executado. Divergências entre esses níveis precisam ser explicitadas.

Nome, tipo e tabelas da referência preenchida não podem vazar para o novo documento. A capa preserva o desenho institucional; autoria, situação e ambiente devem ser preenchidos para cada solução. Referência institucional visual não comprova conformidade com manual que não foi fornecido ou auditado.

## Revisão de documentação existente

Antes de atualizar, identifique a documentação vigente, a versão registrada e as mudanças que o usuário quer refletir. Pergunte quais componentes e fontes devem ser navegados nesta revisão (como fluxos, aplicativos, soluções exportadas, listas, código, modelo semântico, consultas e relatórios) e quais referências complementares ainda serão anexadas. A pergunta deve apontar para fontes concretas que faltam; não pedir novamente o que já está explícito nem tratar a versão anterior como prova da configuração atual.

Toda revisão atualiza a versão, a data de revisão e o histórico. Enquanto minuta, use `0.x`; na primeira versão completa, `1.0.0`; depois, use `major.minor.patch`: some 1 ao patch para correções sem mudança de escopo/comportamento; some 1 ao minor e zere patch para expansão compatível; some 1 ao major e zere minor e patch para alteração ampla de processo, arquitetura ou contrato de uso. Se não houver versão anterior confiável, registre a base adotada e não invente entradas passadas.

Na entrega final, retire do modelo todas as orientações ao preenchente, placeholders, instruções para ampliar tabelas, descrições genéricas dos tópicos e qualquer frase ou tom que apresente o arquivo como modelo. Os tópicos devem conter a descrição efetiva da solução. Ausências viram pendências específicas; itens não aplicáveis recebem justificativa curta.
