# Skill Lab — Project Context 0.1.0

Ambiente local construído sobre o repositório `skill-engineering-lab` existente.
As skills de tecnologia, catálogo, templates, governança, empacotador e CI foram
preservados. A primeira skill universal deste trabalho é `project-context`.

## Arquitetura

```text
skills/universal/project-context/   fonte universal versionada
  SKILL.md                         instruções e roteamento dos seis modos
  scripts/context.py               hashes, mapa de impacto, revisão e integridade
  references/                     inicialização, update, detecção e domínios
  assets/                         resumo, módulo, config e trecho AGENTS.md
tools/install_project_context.py   cópia verificada, sem sobrescrita divergente
tools/demo_project_context.py      cenário completo reproduzível
evaluations/fixtures/              projeto sintético de Python/JSON/YAML/SQL
evaluations/test-cases/            testes automatizados e casos de acionamento
evaluations/results/               métricas e relatório rastreáveis
packages/project-context/          ZIP gerado pelo empacotador existente
.agents/skills/project-context/    instalação local de avaliação (fora do Git)
work/                             simulações e arquivos transitórios (fora do Git)
```

Em cada projeto consumidor: `.project-context/SUMMARY.md`, `modules/*.md`,
`config.json`, `manifest.json` e `history/*.json`. A skill não recebe dados do
projeto em sua pasta. Cada projeto tem identidade/raiz e baselines separados.

## Instalação e uso

Requisitos da skill: Python 3.10+; Git é opcional. O laboratório e seu empacotador
também usam Node.js 18+. Validado nesta máquina com Python 3.14.3 e Git 2.53.0.

No terminal aberto na raiz deste laboratório:

```powershell
python tools/install_project_context.py --project 'C:\caminho\do\projeto'
```

O destino é `<projeto>/.agents/skills/project-context`. Execução repetida idêntica
é segura; instalação divergente é recusada. Para atualizar, compare a instalação
com a fonte, preserve uma cópia fora de `.agents/skills`, remova apenas a versão
selecionada após a revisão e reinstale. O instalador não altera AGENTS.md nem código.
Também é possível extrair o ZIP distribuído nessa mesma pasta. Não copie contextos
de um projeto para a pasta universal.

Acrescente `assets/AGENTS.snippet.md` às instruções do projeto quando desejar
continuidade persistente, preservando regras existentes. Abra uma nova conversa
no projeto e selecione a skill; se não aparecer, reinicie o Codex. Exemplos:

```text
Use $project-context initialize neste projeto e registre dúvidas sem inventar fatos.
Use $project-context resume para continuar a integração da API.
Use $project-context query: qual a regra atual de aprovação? Cite a fonte.
Use $project-context update após esta alteração e valide os módulos afetados.
Use $project-context validate e indique o que está desatualizado.
Use $project-context rebuild porque a arquitetura foi substituída.
```

Os nomes dos modos não são comandos nativos do Codex; são instruções para a skill.
No CLI/IDE a menção explícita usa `$`; a seleção no aplicativo pode aparecer como
skill no seletor. A descoberta local e o reinício quando necessário seguem a
[documentação de skills](https://learn.chatgpt.com/docs/build-skills).

Para diagnóstico sem IA:

```powershell
$contextTool = '.agents/skills/project-context/scripts/context.py'
python $contextTool initialize --project .
python $contextTool resume --project . --task 'integração api'
python $contextTool query --project . --modules integracoes
python $contextTool validate --project .
```

`initialize` só cria estrutura **rascunho**. Para torná-la utilizável, o Codex
investiga e preenche os módulos pelo procedimento `references/update.md`.
`update --input <json>` exige revisão e token de fontes atual. `validate` retorna
2 se houver pendências, 1 para erro e 0 quando estruturalmente consistente.
O script não gera resumos nem responde perguntas sozinho.

## Retomada econômica

Nível 1: resumo limitado a 2.400 caracteres e índice. Nível 2: arquitetura, regras,
componentes, decisões e estado. Nível 3: integrações e problemas específicos.
Nível 4: originais apenas quando a tarefa exige. Módulos têm teto de 6.000 caracteres.
O roteamento por palavras-chave sugere no máximo três módulos; seleção explícita
e decisão do agente resolvem ambiguidades. Nunca carregar todo o manifesto em chat.

Git identifica fontes rastreadas/novas e arquivos dirty; SHA-256 e metadata
comparam o estado. Sem Git, a enumeração do sistema de arquivos fornece a mesma
base de hashes. Cada módulo mantém seu próprio baseline; atualizar um não valida
os demais. Dependências propagam desatualização, inclusive por mudança do texto
de um módulo-base. Arquivos não mapeados aparecem como lacunas.

O resumo fica conservadoramente desatualizado por qualquer mudança elegível.
Uma revisão curta do impacto pode confirmar que seu texto continua correto sem
reler o projeto todo. Fontes locais sempre prevalecem sobre o contexto derivado.

## Automação disponível

Foi verificado `codex-cli 0.178.0-alpha.5` instalado. O mecanismo entregue é a
instrução persistente em AGENTS.md mais ferramentas determinísticas. Ela orienta
o agente a retomar e atualizar; não garante execução em encerramento abrupto.
[AGENTS.md é lido no início do trabalho](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

A [documentação de hooks](https://learn.chatgpt.com/docs/hooks) oferece `Stop` e
`SessionStart` no Codex local, sujeitos à confiança do hook e ao ambiente.
É viável ligar um verificador mecânico a `Stop`, após testar a superfície real.
Não foi configurado nem alegado como testado um hook automático neste trabalho.
`SessionEnd` tem timeout curto e é inadequado para reanálise extensa. Um hook que
apenas atualiza hashes **não** atualiza conhecimento; isso mascararia contexto
obsoleto. Uma automação futura deve detectar deriva e pedir revisão sem confirmar
conteúdo por conta própria. Fluxos com orquestração cloud têm suporte diferente.

A CI adicionada executa testes, cenário e empacotamento em Windows e Linux.
Ela valida a skill, não atualiza semanticamente contextos de projetos consumidores.

## Segurança, limites e evolução

- Filtragem de nomes sensíveis, exclusões e detector heurístico de segredos em
  textos gravados. Não é DLP nem substitui revisão antes de publicar.
- Sem inferência automática de dependências/imports; o mapeamento deve representar
  fontes relevantes. Globs amplos causam mais invalidação.
- Modo rápido depende de metadata confiável. `validate`, `update` e `--strict`
  rehasham tudo; consomem I/O mesmo economizando contexto do modelo.
- Mudanças remotas de Power Platform, agentes e bancos só são cobertas mediante
  export sanitizado ou consulta atual à origem. A fixture apenas ilustra formatos.
- Hash idêntico não prova que um texto esteja correto. Referências, hipóteses e
  revisões semânticas continuam necessárias.
- Lock cobre escritores cooperativos; arquivos são atômicos individualmente,
  não uma transação conjunta. Interrupções ficam detectáveis pelo digest.
- Relocar/copiar contexto exige `rebind` e nova revisão; o manifesto contém caminho
  absoluto local. Não publique caminhos privados inadvertidamente.
- Templates sem informação não contam como contexto confirmado. Rebuild invalida
  a confiança, preserva texto e exige revisão semântica.

Próximas melhorias: avaliar sessões reais independentes com modelo e tokenizer;
testar projetos reais de Power Platform; medir contra busca seletiva nativa;
adicionar verificações remotas opcionais e testar hook de diagnóstico por superfície.
Homologação segue a governança do repositório e ainda não foi concedida.

## Reproduzir a validação

```powershell
python evaluations/test-cases/test_project_context.py
python tools/demo_project_context.py
node tools/skill_lab.mjs validate
node --test tools/build_packages.test.mjs
node tools/build_packages.mjs --lint
node tools/build_packages.mjs --check
```

O cenário preserva suas cópias com e sem Git em `work/demo-<id>/`. Elas terminam
com cancelamento implementado e testado, deriva do limite detectada e contexto
reparado. As métricas públicas não incluem caminhos absolutos pessoais.
