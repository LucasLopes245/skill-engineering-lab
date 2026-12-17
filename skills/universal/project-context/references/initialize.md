# Inicialização

1. Fixe a raiz; em monorepo, escolha o escopo e não reutilize contexto de outro app.
2. Liste arquivos elegíveis, leia README/manifestos e descubra pontos de entrada.
   Priorize fontes de arquitetura, regras e estado. Não leia bibliotecas vendorizadas.
3. Execute `python <skill>/scripts/context.py initialize --project <raiz>`.
   Se tiver um mapa de módulos próprio, passe `--config <arquivo.json>`.
4. Ajuste `.project-context/config.json`: fontes relativas por glob, palavras-chave
   e dependências entre módulos. O glob `src/*` inclui subpastas (fnmatch Python).
   Evite um `*` em todos os módulos: invalidaria todo o contexto por qualquer mudança.
5. Investigue objetivos/escopo, arquitetura/diretórios, tecnologias, componentes,
   integrações/dependências, regras de negócio, decisões/justificativas, convenções,
   concluídos, estado, pendências, problemas, restrições e documentos relevantes.
6. Preencha resumo e módulos pelo fluxo de `update`. O resumo tem até 2.400
   caracteres; cada módulo até 6.000. Divida um módulo por domínio quando exceder.
   Não duplique detalhes no resumo; use referências. Se algo não é conhecido,
   declare a dúvida e a evidência que falta, sem inferir fatos de nomes de arquivos.
7. Execute `validate`. Código 2 indica pendência de revisão, não falha do Python.

Os templates iniciam como rascunhos; isso impede uma estrutura vazia de parecer
um levantamento concluído. Pode-se confirmar um módulo com informação
explicitamente desconhecida usando `unknown_reason`, preservando a dúvida no texto.
Revise manualmente o contexto antes de versionar. Manifesto contém caminhos,
hashes e identidade local; nunca valores dos arquivos originais.
