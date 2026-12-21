# Expressões WDL e processamento de dados

Exemplos adaptáveis, **não executados**. Nomes de ações e campos são sintéticos: confirme-os nas entradas e saídas reais.

## Onde a expressão é escrita

| Local | Forma |
|---|---|
| Editor de expressões (fx) de um campo | sem `@` |
| Texto misturado com valores (interpolação) | `@{...}` |
| Trigger condition e modo avançado de `Filter array` | começa com `@` |
| `Filter Query` de Get items | sintaxe OData, não WDL (valores dinâmicos podem ser inseridos nela) |

Nome de ação em expressão usa `_` no lugar de espaços: `Get items` vira `Get_items`.

## Expressões básicas

| Necessidade | Expressão | Pré-condição |
|---|---|---|
| Campo do gatilho | `triggerBody()?['Campo']` | schema confirmado |
| Corpo de ação | `body('Get_item')` | ação executada |
| Itens de Get items | `body('Get_items')?['value']` | ação bem-sucedida |
| Quantidade | `length(body('Get_items')?['value'])` | array |
| ID do único resultado | `first(body('Get_items')?['value'])?['ID']` | somente no ramo com quantidade = 1 |
| Fallback para nulo | `coalesce(item()?['Texto'],'')` | não trata string vazia |
| Vazio ou nulo em texto | `empty(trim(coalesce(triggerBody()?['Texto'],'')))` | texto |
| Normalizar texto | `toLower(trim(coalesce(item()?['Title'],'')))` | texto ou nulo |
| Elemento corrente | `item()?['ID']` | Select, Filter array ou loop |
| Item de loop nomeado | `items('Apply_to_each')?['ID']` | dentro daquele loop |
| Remover duplicados | `union(body('Select_IDs'), body('Select_IDs'))` | array de escalares sem nulos |
| Texto JSON para objeto | `json(outputs('Compose_Texto_Json'))` | texto válido; não aplicar a objeto |
| Objeto para texto | `string(outputs('Compose_Objeto'))` | transporte como texto |
| Hoje no fuso do negócio | `convertTimeZone(utcNow(),'UTC','E. South America Standard Time','yyyy-MM-dd')` | fuso confirmado |
| Dia seguinte | `addDays(variables('DataRef'),1,'yyyy-MM-dd')` | data válida |

## Diagnóstico de `InvalidTemplate`
1. Abrir a primeira ação com falha e copiar a mensagem completa.
2. Ver o output bruto da ação referenciada: é objeto ou array? Há `body`?
3. Conferir escopo (dentro ou fora do loop), ramo ignorado, nulo, índice e grafia.

`?` evita erro em propriedade ausente, mas **não transforma array em objeto**. "Array elements can only be selected using an integer index" indica acesso por nome sobre um array: trate a cardinalidade, não use `coalesce` para encobrir.

Não presuma curto-circuito em `if`, `and` ou `or` (a documentação consultada não o garante): proteja acessos arriscados com um `Condition` antes.

## Select, Filter array e associação
- `Select` em modo texto produz escalares (`item()?['CategoriaId']`); em modo chave/valor produz objetos. `union` compara o elemento inteiro.
- `Filter array` cruzando com loop externo (modo avançado):
```text
@equals(item()?['CategoriaId'], items('Apply_to_each_categoria')?['ID'])
```
- Compare tipos iguais (número com número).
- Agregue métricas no grão original antes de expandir relações de um para muitos: horas de um registro com três tags não podem ser somadas três vezes.

## Soma com XPath (opcional)
Para um array `Select_Horas` com objetos `{"horas": 2.5}`:
```text
xpath(xml(addProperty(json('{}'),'root',addProperty(json('{}'),'row',body('Select_Horas')))),'sum(/root/row/horas)')
```
[Doc] `xml()` exige uma única propriedade raiz que não seja array, por isso o encapsulamento. Trate antes array vazio, nulos e texto não numérico, e valide precisão decimal. Alternativa: loop sequencial com variável. Não escreva em variável compartilhada em loop paralelo.

## Datas
- `formatDateTime` formata; **não converte fuso**. Use `convertTimeZone`, `convertFromUtc` ou `convertToUtc`.
- Distinga data pura de instante. Não acrescente `Z` a uma hora local.
- Para a janela de um dia local, converta as duas meias-noites para UTC e use fim exclusivo. Fim da janela de hoje:
```text
convertTimeZone(concat(addDays(variables('HojeLocal'),1,'yyyy-MM-dd'),'T00:00:00'),'E. South America Standard Time','UTC','yyyy-MM-ddTHH:mm:ssZ')
```
- Teste meia-noite, data nula e horário de verão quando o fuso o adotar.

## Texto, HTML e JSON
- Monte JSON como objeto (`Compose`, `Select`), não por concatenação de texto livre.
- Escape conteúdo dinâmico em HTML e Adaptive Cards.
- Quebra de linha: `decodeUriComponent('%0A')`. Apóstrofo dentro de literal WDL é duplicado (`''`).

## Fonte
- https://learn.microsoft.com/en-us/azure/logic-apps/expression-functions-reference (referência WDL compartilhada com Logic Apps; confirme disponibilidade no Power Automate). Consultada em 10/12/2026.

## Cardinalidade (revisão 15/12/2026)
[Doc] `first()` em array vazio retorna nulo: https://learn.microsoft.com/en-us/power-automate/expression-cookbook. Isso não confirma o schema nem unicidade. Use ramos 0/1/N quando a regra exigir um único registro; Top Count = 2 pode detectar multiplicidade em uma busca filtrada corretamente, mas não prova completude de uma consulta limitada. Não esconda duplicatas escolhendo o primeiro sem regra de negócio.
