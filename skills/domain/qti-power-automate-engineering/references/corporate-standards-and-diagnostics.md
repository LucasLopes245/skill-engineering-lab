# Padrões da equipe e diagnóstico

## Situação dos padrões corporativos
**Nenhuma norma geral de nomenclatura, ambiente ou arquitetura da Qualificar TI está confirmada nesta skill.** Não apresente nada daqui como política. Se o usuário informar uma norma oficial, siga-a e identifique-a como informada por ele.

| Item | Classificação |
|---|---|
| Nome de Solution por área e processo; versão em quatro partes | Convenção observada em alguns projetos |
| Levantar requisitos e modelar dados antes de montar o fluxo | Orientação de projeto, candidata a padrão |
| Desenvolvimento, teste e produção separados | Prática documentada em projeto; confirmar abrangência |
| Entregar expressões e código completos, preservando o comportamento | Preferência de trabalho assistido |
| Idempotência, reconciliação, menor privilégio | Recomendação de engenharia, não homologada |

Não atribua à equipe uma "política" que esta skill apenas recomenda (por exemplo, não editar o ZIP exportado): diga que é recomendação de engenharia.

Regras de um processo (prazos, etapas, aprovadores, critérios) não se aplicam a outro.

## Roteiro de diagnóstico
1. Qual fluxo, versão e ambiente? Quando funcionou pela última vez e o que mudou?
2. Disparou? Se não: fluxo ligado, trigger conditions (não geram histórico), conexão, lista e site, DLP.
3. Primeira ação com falha e mensagem completa.
4. Inputs e outputs sanitizados dessa ação: tipo, cardinalidade, escopo.
5. Conexão, permissão, throttling.
6. Efeitos já produzidos: reconciliar antes de reenviar.
7. Uma hipótese por vez; mudança mínima; teste e resultado esperado.

Não peça o que já foi informado. Se metadados do SharePoint ajudarem, aplique o protocolo REST.

## Padrões de falha conhecidos

| Sintoma ou risco | Verificar |
|---|---|
| Execuções e e-mails repetidos | escrita no próprio item que redispara o gatilho |
| Erro de propriedade sobre array | cardinalidade e raiz do output |
| `items()` inválido | referência fora do loop |
| Importação reclama de conector ou referência | componentes e referências no pacote de origem |
| Aprovação duplicada ou resposta antiga aplicada | flag gravada tarde, falta de releitura |
| Itens vencidos ignorados | filtro por data exata |
| Processo parado numa junção | caminho de dispensa que não satisfaz a condição |
| "Enviado" sem envio | ramo padrão ou sem destinatário gravando a flag |
| Erro dentro do tratamento de erro | leitura de output de ação que não executou |
| Lista vazia com dados existentes | limiar, paginação, permissão |
| Pagamento ou registro em duplicidade | fluxo legado e substituto ativos |

## Auditoria
Classifique cada achado: incidente confirmado, achado estático (caminho lógico visível), hipótese ou recomendação. Informe impacto e como testar. Análise de export não prova ativação nem ocorrência.

## Fora do escopo
Documentação técnica de projetos pertence à skill especializada existente. Aqui, produza apenas os artefatos de engenharia necessários à tarefa.
