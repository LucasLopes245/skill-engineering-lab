# Atualização incremental

Execute `resume --strict` antes da revisão quando a fidelidade dos timestamps
for incerta. `validate` e `update` sempre recalculam hashes das fontes elegíveis.
Leia os arquivos alterados dos módulos relevantes. Em Git, use o `git_head` da
última atualização no manifesto somente se precisar de histórico; confira
`git diff <base> -- <caminhos>` e `git diff --cached -- <caminhos>`, sem carregar
diffs do repositório inteiro. Se a base não existe mais, use hashes e fontes atuais.

Prepare um JSON UTF-8 fora das fontes indexadas (por exemplo, em
`.project-context/pending-update.json`):

```json
{
  "revision": 0,
  "scan_token": "valor retornado por resume após a última mudança",
  "note": "Registrado o contrato de consulta da API após implementação.",
  "summary": "# Projeto\nObjetivo, estado, índice e próximos passos verificados.",
  "modules": {
    "componentes": {
      "content": "# Componentes\nConfirmado: API atende consultas. Fonte: src/api.py, função handle, verificada nesta revisão.\nPendente: persistência.",
      "evidence": ["src/api.py"]
    }
  }
}
```

`summary` é opcional. `content` é o conteúdo completo **somente do módulo**
modificado: remova afirmações obsoletas e preserve fatos ainda válidos. Não
regrave módulos sem mudança semântica, exceto para confirmar que permanecem
válidos após revisão das fontes. `evidence` lista fontes existentes indexadas e
mapeadas; detalhes de símbolo/seção e data ficam no Markdown. Quando não há
evidência, use `unknown_reason` e deixe a ausência explícita no texto.

```text
python <skill>/scripts/context.py update --project <raiz> --input <json>
python <skill>/scripts/context.py validate --project <raiz>
```

O token detecta mudanças de fontes/configuração entre leitura e gravação; a revisão
impede sobrescrita por sessões concorrentes. Uma sessão por projeto deve editar o
contexto por vez. O lock impede escritores do script simultâneos. Cada arquivo é
gravado atomicamente e o manifesto por último; uma interrupção entre arquivos
aparece como documento divergente na validação. Não há transação entre arquivos.

Módulos não atualizados mantêm seus próprios hashes anteriores e continuam
desatualizados. Dependências propagam essa marca transitivamente. O resumo fica
conservadoramente desatualizado após qualquer mudança de fonte; revise-o sem
reler todos os módulos. Um módulo dependente pode exigir apenas confirmar que
seu conteúdo continua válido. `rebuild` preserva texto e histórico, mas invalida
confiança em todos os módulos; não é um atalho para limpar alertas.

O histórico guarda eventos, fontes alteradas, resumo atualizado e `note` (até 500
caracteres), não cópias do conteúdo. Descreva a mudança relevante na nota.
Use Git para histórico textual.
Remova o JSON transitório após aplicar; nunca coloque valores sensíveis nele.
