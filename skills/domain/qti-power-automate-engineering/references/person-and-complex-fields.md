# Person, Claims, Lookup, Choice e escopo de loops

Exemplos sintéticos e adaptáveis, **não executados**. Marcas: **[Doc]** documentado pela Microsoft; **[Obs]** observado em projetos, sem teste comprovado; **[Confirmar]** verificar no designer e no output bruto.

## Sumário
Contexto de edição · Get item e Get items · Person · Email, UPN e Claims · Fallback de responsável · Lookup · Choice · Apply to each

## Antes de escrever a expressão
1. Veja o output bruto da ação (histórico da execução) e confirme nomes internos e formato.
2. Defina a cardinalidade: simples (objeto) ou múltiplo (array); 0, 1 ou N registros.
3. As expressões abaixo vão no **editor de expressões (fx)** do campo indicado, sem `@`, salvo quando mostradas com `@`.

O designer também gera caminhos achatados, como `triggerBody()?['Responsavel/Email']`. Use a forma que o seu output confirmar.

## Get item e Get items
| Ação | Retorno | Acesso |
|---|---|---|
| `Get item` | um objeto (por ID) | `body('Get_item')?['Responsavel']?['Email']` |
| `Get items` | coleção em `value` | trate 0, 1 e N antes de acessar um elemento |

Para exigir um único registro: `Condition` com `length(body('Get_items')?['value'])` igual a `1` e, **dentro desse ramo**:
```text
first(body('Get_items')?['value'])?['Responsavel']?['Email']
```
O comportamento de `first()` com array vazio não está documentado na referência consultada: mantenha a condição.

## Person
Formato lido, usualmente `Claims`, `DisplayName`, `Email` (entre outros) **[Confirmar]**.

**Simples, leitura.** Campo "To" de um e-mail:
```text
triggerBody()?['Responsavel']?['Email']
```

**Múltiplo, leitura.** Monte a lista sem `Apply to each`:
1. `Select` chamado `Select_Emails` — From (fx): `coalesce(triggerBody()?['Participantes'], json('[]'))`; Map em modo texto (fx): `item()?['Email']`.
2. `Filter array` chamado `Filter_Emails` — From: `body('Select_Emails')`; modo avançado:
```text
@not(empty(item()))
```
3. Campo "To" (fx):
```text
join(union(body('Filter_Emails'), body('Filter_Emails')), ';')
```
Se o resultado for vazio, não envie: registre a exceção.

**Preenchimento (Create item / Update item) [Confirmar]**
- Simples: campo `Responsavel Claims`, com o Claims lido de outra coluna Person ou montado a partir de identidade validada.
- Múltiplo: alterne o campo para entrada de array inteiro (o nome do botão varia) e forneça:
```json
[
  { "Claims": "i:0#.f|membership|pessoa1@contoso.com" },
  { "Claims": "i:0#.f|membership|pessoa2@contoso.com" }
]
```
Para gerar esse array a partir de uma lista de UPNs: `Select` com From = o array, chave `Claims`, valor (fx):
```text
concat('i:0#.f|membership|', item())
```
Os formatos de gravação não constam na referência do conector, que declara os campos como dinâmicos. Teste com um item descartável.

## Email, UPN e Claims
| Valor | Para quê |
|---|---|
| `Email` / `mail` | endereço de envio |
| `userPrincipalName` (UPN) | identidade de entrada da conta; **pode diferir do e-mail** |
| `Claims` | identificador do principal para gravar em coluna Person |

- [Doc] A ação **Get user profile (V2)** do Office 365 Users devolve `userPrincipalName` e `mail`: `outputs('Get_user_profile_(V2)')?['body/userPrincipalName']` (confirme o nome da ação no seu fluxo).
- [Obs] Para membro interno, o Claims usual é `i:0#.f|membership|` seguido do UPN. Não acrescente o prefixo a um Claims já completo.
- Convidados, grupos e identidades externas usam outros formatos: não monte à mão; reutilize um Claims obtido do próprio SharePoint.

## Fallback de responsável
Regra de exemplo: usar o Diretor; se vazio, a Coordenação. Confirme a regra com o dono do processo.

**Origem em `Get item`** (campo `Responsavel Claims`):
```text
if(empty(coalesce(body('Get_item')?['Diretor']?['Claims'], '')), body('Get_item')?['Coordenacao']?['Claims'], body('Get_item')?['Diretor']?['Claims'])
```

**Origem em `Get items`, somente no ramo com um registro**, com fallback vindo do gatilho:
```text
if(empty(coalesce(first(body('Get_items')?['value'])?['Diretor']?['Claims'], '')), triggerBody()?['Coordenacao']?['Claims'], first(body('Get_items')?['value'])?['Diretor']?['Claims'])
```
- No ramo com zero registros, use o fallback ou registre exceção; com dois ou mais, trate como erro de dados ou aplique regra explícita com `Order By`.
- Se os dois valores forem vazios, o resultado é vazio: valide com um `Condition` antes de gravar ou enviar.
- `coalesce` sozinho não serve quando o primeiro valor pode ser texto vazio.

## Lookup
| Caso | Leitura | Gravação [Confirmar] |
|---|---|---|
| Simples | `triggerBody()?['Projeto']?['Id']` e `?['Value']` | campo `Projeto Id` |
| Múltiplo | array; `Select` com `item()?['Id']` | array `[{"Id": 1}, {"Id": 2}]` |

- O ID vale somente na lista de destino do lookup.
- [Doc] Lookup multivalor não pode ser filtrado em OData: filtre no fluxo.
- [Doc] `Get items` falha acima de 12 colunas lookup: use `Limit Columns by View`.

## Choice
**Simples**
```text
triggerBody()?['Status']?['Value']
```
Gravação: campo `Status Value` **[Confirmar]**.

**Múltiplo.** `Select` chamado `Select_Tags` — From: `coalesce(triggerBody()?['Tags'], json('[]'))`; Map em modo texto: `item()?['Value']`. Depois, em um `Condition`:
```text
contains(body('Select_Tags'), 'Urgente')
```
Gravação como array inteiro **[Confirmar]**:
```json
[ { "Value": "Urgente" }, { "Value": "Financeiro" } ]
```
Em trigger condition, colunas múltiplas são difíceis de avaliar com segurança: prefira filtrar dentro do fluxo.

## Apply to each: escopo e cardinalidade
- O designer cria o loop automaticamente quando você usa conteúdo dinâmico de um array. Se o contrato é "um único registro", valide a quantidade e use `first()` em vez do loop.
- [Doc] `item()` é o elemento atual da ação repetitiva (Select, Filter array, loop); `items('Nome_do_loop')` é o do loop nomeado e só vale **dentro** dele.
- Em loops aninhados, `item()` aponta para o escopo mais próximo; use `items('...')` para o externo.
- Depois do loop não existe "item atual". Para levar resultados adiante, prefira `Select`; se precisar de loop, use `Append to array variable`.
- Com concorrência ligada, a ordem não é garantida e `Set variable` pode ser sobrescrito.

## Limitações
Formatos variam por conector, coluna e versão do designer. Nada aqui substitui o output bruto do fluxo do usuário.

## Fontes (10/12/2026)
- https://learn.microsoft.com/en-us/connectors/sharepoint/
- https://learn.microsoft.com/en-us/connectors/office365users/
- https://learn.microsoft.com/en-us/azure/logic-apps/expression-functions-reference
- https://learn.microsoft.com/en-us/sharepoint/dev/business-apps/power-automate/sharepoint-connector-actions-triggers
