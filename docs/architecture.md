# Arquitetura

`skills/{universal,technology,domain,meta}/<nome>/SKILL.md` é a biblioteca central. Cada skill segue Agent Skills: frontmatter YAML com `name` e `description`, corpo Markdown, e recursos opcionais `scripts/`, `references/`, `assets/` quando necessários. `.agents/skills/` contém apenas skills que o Codex deve descobrir ao trabalhar neste repositório; a biblioteca central não é instalada por simples presença.

Universal atua em diferentes projetos sem impor stack. Tecnológica é específica de linguagem, ferramenta ou plataforma. Domínio trata processo de negócio. Meta cria, audita ou mantém skills. `AGENTS.md` contém regras persistentes do repositório; skill encapsula fluxo reutilizável acionado por tarefa; ferramenta ou MCP executa ações e obtém dados; subagente delega trabalho delimitado; script automatiza lógica determinística; referência guarda informação consultada sob demanda.

Fluxo: proposta → pesquisa → implementação → validação → avaliação → homologação → distribuição seletiva → monitoramento. `skills/catalog.json` registra o que é publicado e `packages/` contém os ZIPs gerados a partir dessas fontes (ver `packaging.md`).
