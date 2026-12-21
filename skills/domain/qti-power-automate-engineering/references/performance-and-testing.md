# Desempenho e validação

## Diagnóstico antes de otimizar [Rec]
Meça: duração por ação, chamadas remotas por item, páginas, retries, volume, payload e concorrência. Sem medição, apresente hipóteses.

## Padrões [Rec]
- **N+1** (consulta dentro de loop): consulte o conjunto de uma vez, projete e deduplique IDs com `Select` e `union`, consulte a dimensão por conjunto e associe localmente.
- Filtro por vários IDs: monte `ID eq 1 or ID eq 2` em blocos limitados e verifique o tamanho da URL; não presuma suporte a `in`.
- Filtre na origem, traga só as colunas necessárias, pagine.
- `Filter array` repetido custa itens × dimensões: para grandes volumes, segmente e meça.
- Remova o `Apply to each` sobre resultado que é único por contrato, mas só depois de validar a cardinalidade.
- Paralelismo ajuda operações independentes. Não prescreva grau fixo sem medir: verifique ordem, dependências, variáveis, escritas no mesmo recurso, idempotência, efeitos externos e throttling; comece pequeno em teste autorizado. Para cruzamentos locais, valide 0/1/N e compare IDs e resultados, não apenas duração.
- Loop não é antipadrão por si: escrita por registro exige loop.

## Equivalência e benchmark [Rec]
Mesmo conjunto de dados, parâmetros, ambiente e versão; execuções alternadas e repetidas; compare conjunto de IDs, agregados e estados, não só o total; reporte mediana e dispersão. Resultado incompleto ou diferente não é ganho. Não prometa percentual nem use a melhor execução como compromisso.

## Testes proporcionais ao risco [Rec]

| Risco | Mínimo |
|---|---|
| Baixo (leitura, texto) | um caso positivo e um nulo ou vazio |
| Médio (grava dados) | + 0/1/N, permissão negada, reexecução |
| Alto (dinheiro, acesso, exclusão, comunicação externa) | + concorrência, falha após o efeito, cancelamento, resposta atrasada, ambiente isolado e plano de recuperação |

Registre versão, dados sintéticos, esperado, observado, run ID anonimizado, efeito no destino e resultado (PASS, FAIL, BLOCKED, NOT RUN). Execução verde não prova resultado de negócio; export ou ZIP não prova ativação. Teste manual ou reenvio de uma execução repete efeitos reais: avise antes.

## Fontes (10/12/2026)
- https://learn.microsoft.com/en-us/power-automate/limits-and-config
- https://learn.microsoft.com/en-us/sharepoint/dev/business-apps/power-automate/guidance/working-with-get-items-and-get-files
