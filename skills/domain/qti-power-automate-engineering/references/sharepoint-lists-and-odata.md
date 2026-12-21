# SharePoint Lists, OData e paginação

Se schema, índice, configuração ou amostra forem desconhecidos, use o protocolo de `sharepoint-rest-api.md`. REST e conector podem devolver estruturas diferentes.

## Colunas
- Nome de exibição não é nome interno (nomes com espaço ou acento aparecem codificados, como `_x0020_`). Renomear o título não muda o nome interno.
- Formas usuais no conector, **a confirmar no output**:

| Tipo | Leitura | Observação |
|---|---|---|
| Choice simples | `triggerBody()?['Status']?['Value']` | em Update item, campo `Status Value` |
| Sim/Não | `triggerBody()?['Ativo']` | `true`/`false`, sem aspas |
| Person simples | `...?['Responsavel']?['Email']` ou `['Claims']` | Claims não é endereço de e-mail |
| Lookup simples | `...?['Projeto']?['Id']` e `['Value']` | ID é local à lista de destino |
| Choice/Person/Lookup múltiplos | array | use Select, Filter array ou loop |

- Leitura e gravação detalhadas de Person, Claims, Lookup, Choice e escopo de loops: `person-and-complex-fields.md`.
- Colunas trazidas por um lookup são somente leitura.
- [Rec] Colunas obrigatórias podem bloquear criação por fluxo mesmo ocultas no formulário. Não remova obrigatoriedade sem autorização; valide por etapa.
- Lookup nativo não relaciona listas de sites diferentes: use chave externa explícita, réplica governada ou outra base. Não presuma IDs iguais entre listas replicadas.

## Get item e Get items
- `Get item` retorna objeto; `Get items` retorna coleção em `value`.
- [Rec] Quando a regra exige exatamente um resultado, use `Top Count` = 2 e trate 0, 1 e 2+. `Top Count` = 1 esconde duplicidade. Para "o mais recente", defina `Order By`.

## Filter Query
Sem o prefixo `$filter=`. Exemplos independentes com nomes sintéticos:
```text
Status eq 'Pendente'
ProjetoId eq 123
Projeto/Title eq 'Exemplo'
Prazo lt '2026-01-01T00:00:00Z'
startswith(Title,'A')
```
- [Doc] Operadores: `eq ne lt le gt ge`, `and`/`or`, `startswith(Col,'x')`, `substringof('x',Col)`. A referência REST lista como não suportados, em itens de lista, `endswith`, `tolower`, `toupper`, `trim`, `concat`, `replace`, `substring`, aritmética e `$skip`.
- [Doc] Colunas lookup e Person **multivalor** não podem ser filtradas assim: filtre no fluxo ou revise o modelo.
- Texto dinâmico: duplique apóstrofos antes de inserir.
```text
replace(variables('Termo'), decodeUriComponent('%27'), decodeUriComponent('%27%27'))
```
- Valide IDs e datas antes de concatenar; não aceite operadores vindos do usuário.

## Volume
- [Doc] Get items traz 100 itens por padrão segundo o guia (a referência do conector descreve "todos"): defina `Top Count` explicitamente e confira o resultado.
- [Doc] `Top Count` vai até 5.000 (limiar de exibição). Para mais, ligue **Settings > Pagination** (o teto depende do perfil da licença).
- [Doc] Com mais de 5.000 itens e filtro, Get items pode retornar vazio se não houver correspondência nos primeiros 5.000; o guia indica habilitar a paginação. [Rec] Além disso, filtre por colunas indexadas e seletivas e reconcilie a contagem: paginação não elimina o limiar de consulta.
- [Doc] O conector SharePoint limita 600 chamadas por 60 segundos por conexão.
- [Rec] Vazio não prova ausência quando a consulta pode estar incompleta. Faixas de ID ajudam no diagnóstico; IDs não são contíguos nem formam snapshot.
- `Limit Columns by View` reduz colunas e evita o limite de colunas lookup.

## Anexos e arquivos
- Valide zero, um e vários anexos; use o identificador na ação de conteúdo e o nome só para exibição.
- No evento de criação, anexos podem ainda não estar gravados: use um estado "pronto" em vez de atraso fixo.
- [Doc] O conector aceita anexos de item de até 90 MB.
- Falha de leitura não é inexistência: crie pasta ou arquivo somente após distinguir 404 de 403, 429 e 5xx. Verificar e depois criar não é atômico.

## Fontes (10/12/2026)
- https://learn.microsoft.com/en-us/sharepoint/dev/business-apps/power-automate/guidance/working-with-get-items-and-get-files
- https://learn.microsoft.com/en-us/sharepoint/dev/sp-add-ins/use-odata-query-operations-in-sharepoint-rest-requests
- https://learn.microsoft.com/en-us/connectors/sharepoint/
- https://learn.microsoft.com/en-us/troubleshoot/sharepoint/lists-and-libraries/items-exceeds-list-view-threshold
