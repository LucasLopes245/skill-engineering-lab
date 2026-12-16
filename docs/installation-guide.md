# Instalação e sincronização

## Preparação em outro computador

Instale Git, Node.js 18+ e Codex. Autentique-se no GitHub pelo fluxo oficial (`gh auth login --web`) ou use o gerenciador de credenciais do Git. Clone `https://github.com/LucasLopes245/skill-engineering-lab.git`; abra a pasta no Codex e leia `AGENTS.md`, `CATALOG.md`, `docs/roadmap.md` e `CHANGELOG.md`. Execute `node tools/skill_lab.mjs validate`.

## Seleção e instalação

Para baixar e instalar pelo navegador, veja o `README.md`. Pacotes publicados podem não estar homologados (veja o estado no catálogo); para instalação em projetos, prefira as homologadas. O Codex descobre skills de projeto em `.agents/skills/` e de usuário em `~/.agents/skills/` (Windows: `%USERPROFILE%\.agents\skills\`). Para um projeto externo, copie uma skill selecionada para `<projeto>/.agents/skills/<nome>/`; para escopo global, copie para `~/.agents/skills/<nome>/`. Copie a pasta inteira, incluindo recursos. Por categoria, selecione explicitamente cada skill homologada do catálogo; nunca copie `skills/` inteiro por padrão.

Antes de copiar ou atualizar, compare nome, versão declarada e conteúdo; se o destino existir e divergir, faça backup e revisão manual, sem sobrescrever. Valide origem e destino com `node tools/skill_lab.mjs validate <diretorio-da-skill>`. Para atualizar, revise diferenças e substitua somente após aprovação do usuário responsável pelo destino. Para desinstalar, confirme que a pasta pertence à instalação escolhida e remova apenas essa pasta. A versão da biblioteca é o commit Git; uma skill pode declarar `metadata.version` no frontmatter. Registre commit e destino no histórico local do projeto consumidor quando necessário.

## Sincronização

No início: `git pull --ff-only`. Ao concluir etapa: `node tools/skill_lab.mjs validate`, `git status`, `git add <arquivos>`, `git commit -m "descrição"`, `git push origin main`. Em outro computador, repita o pull. Se houver divergência, inspecione e resolva antes de novo push; não force push. Documentação versionada é a fonte de continuidade, independente do histórico de chat.
