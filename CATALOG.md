# Catálogo

## Competências publicadas

Gerado a partir de `skills/catalog.json`. Publicação **não** significa homologação.

<!-- catalogo:inicio -->

### Funciona na minha IA?

✅ carregada e testada · 🟢 instalada, uso não testado · ⚪ formato compatível, não testado · ⚠️ pode ser recusada (veja os detalhes)

| Competência | ChatGPT | Claude | Claude Code | Codex | Copilot Studio |
| --- | :---: | :---: | :---: | :---: | :---: |
| Power Automate (Microsoft) | 🟢 | ⚪ | ⚪ | ⚪ | ⚪ |
| Copilot Studio YAML (CAT) | 🟢 | ⚪ | ⚪ | ⚪ | ⚪ |
| Canvas Apps (Microsoft) | 🟢 | ⚪ | ⚪ | ⚪ | ⚪ |
| Dataverse | ✅ | ⚪ | ⚪ | ⚪ | ⚪ |
| Eval Guide | 🟢 | ⚪ | ⚪ | ⚪ | ⚪ |
| Copilot Studio Workflow (FastTrack) | 🟢 | ⚪ | ⚪ | ⚪ | ⚪ |
| Power Platform Solution Compare | 🟢 | ⚠️ | ⚪ | ⚪ | ⚪ |
| Project Context | ⚪ | ⚪ | ⚪ | 🟢 | ⚪ |

### Automação (Power Automate)

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Power Automate (Microsoft)](skills/technology/power-automate-ms-referencia/SKILL.md) | Construção e diagnóstico de fluxos, definições, conexões e erros. | Ao criar ou depurar um fluxo e precisar de orientação técnica. | 2.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/automation/power-automate-ms-referencia-v2.1.0.zip)** |

<details>
<summary>Detalhes: Power Automate (Microsoft)</summary>

- **Tipo:** Adaptação (referência documental)
- **Autoria e licença:** Microsoft, MIT ([fonte oficial](https://github.com/microsoft/power-platform-skills/tree/740b196a456127dbba7e535bdd70cac5e0b66cb2/plugins/power-automate))
- **Dependências:** Nenhuma. Não acessa ambientes.
- **Validação:** Instalada no ChatGPT; uso não testado.
- **Exemplo de pedido:** “Meu fluxo falha com InvalidTemplate. Que informações você precisa e como corrigir?”
- **Arquivos-fonte:** [skills/technology/power-automate-ms-referencia](skills/technology/power-automate-ms-referencia)

</details>

### Agentes de IA (Copilot Studio)

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Copilot Studio YAML (CAT)](skills/technology/copilot-studio-yaml-referencia/SKILL.md) | Autoria em YAML de tópicos, ações e conhecimento, com padrões e esquemas. | Para agentes Copilot Studio Classic/Standard editados em YAML. Confirme o tipo do agente antes. | 1.0.11 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/ai-agents/copilot-studio-yaml-referencia-v1.0.11.zip)** |

<details>
<summary>Detalhes: Copilot Studio YAML (CAT)</summary>

- **Tipo:** Adaptação (referência documental)
- **Autoria e licença:** Microsoft Copilot Studio CAT Team, MIT ([fonte oficial](https://github.com/microsoft/skills-for-copilot-studio/tree/9c42d3a612c6e06389b6e5b4eed579aaed1a8b63))
- **Dependências:** Nenhuma. Validação, push e testes exigem o plugin original.
- **Validação:** Instalada no ChatGPT; uso não testado.
- **Exemplo de pedido:** “Escreva o YAML de um tópico que coleta o número de um chamado.”
- **Arquivos-fonte:** [skills/technology/copilot-studio-yaml-referencia](skills/technology/copilot-studio-yaml-referencia)

</details>

### Aplicativos (Power Apps)

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Canvas Apps (Microsoft)](skills/technology/canvas-apps-referencia/SKILL.md) | Guia de design e técnico, planejamento e verificações de qualidade. | Ao planejar ou revisar um app Canvas (.pa.yaml). | 2.1.1 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/applications/canvas-apps-referencia-v2.1.1.zip)** |

<details>
<summary>Detalhes: Canvas Apps (Microsoft)</summary>

- **Tipo:** Adaptação (referência documental)
- **Autoria e licença:** Microsoft, MIT ([fonte oficial](https://github.com/microsoft/power-platform-skills/tree/740b196a456127dbba7e535bdd70cac5e0b66cb2/plugins/canvas-apps))
- **Dependências:** Nenhuma. Não compila nem abre apps.
- **Validação:** Instalada no ChatGPT; uso não testado.
- **Exemplo de pedido:** “Revise o layout desta tela e liste problemas de acessibilidade.”
- **Arquivos-fonte:** [skills/technology/canvas-apps-referencia](skills/technology/canvas-apps-referencia)

</details>

### Dados e integração (Dataverse)

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Dataverse](skills/technology/dataverse-referencia/SKILL.md) | Consultas, dados, metadados, soluções, segurança e administração. | Dúvidas de modelagem, consultas OData/Web API e ciclo de vida de soluções. | 1.20.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/data-and-integration/dataverse-referencia-v1.20.0.zip)** |

<details>
<summary>Detalhes: Dataverse</summary>

- **Tipo:** Adaptação (referência documental)
- **Autoria e licença:** Microsoft, MIT ([fonte oficial](https://github.com/microsoft/Dataverse-skills/tree/d4c596ab8607fe4d2093365ff5e260562fa70a62))
- **Dependências:** Nenhuma. Sem MCP, CLI ou acesso a ambientes.
- **Validação:** Carregada e usada em um teste sintético no ChatGPT (15/12/2026).
- **Exemplo de pedido:** “Como filtrar contas ativas pela Web API do Dataverse?”
- **Arquivos-fonte:** [skills/technology/dataverse-referencia](skills/technology/dataverse-referencia)

</details>

### Testes e qualidade

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Eval Guide](skills/technology/eval-guide-referencia/SKILL.md) | Planejar avaliações de agentes, gerar casos e triar falhas. | Antes e depois de testar um agente Copilot Studio. | 1.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/testing-and-quality/eval-guide-referencia-v1.1.0.zip)** |

<details>
<summary>Detalhes: Eval Guide</summary>

- **Tipo:** Adaptação (referência documental)
- **Autoria e licença:** Microsoft, MIT ([fonte oficial](https://github.com/microsoft/eval-guide/tree/353970943c5f310a74b8b809ee2fa89a826451d5))
- **Dependências:** Nenhuma. Não executa testes.
- **Validação:** Instalada no ChatGPT; uso não testado.
- **Exemplo de pedido:** “Monte 10 casos de teste para um agente que responde dúvidas de RH.”
- **Arquivos-fonte:** [skills/technology/eval-guide-referencia](skills/technology/eval-guide-referencia)

</details>

### ALM e versionamento

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Copilot Studio Workflow (FastTrack)](skills/technology/copilot-studio-workflow-referencia/SKILL.md) | Ciclo pull, revert, push e publish, empacotamento de soluções e armadilhas. | Ao organizar o versionamento e a publicação de um agente. | 1.0.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/alm-and-versioning/copilot-studio-workflow-referencia-v1.0.0.zip)** |
| [Power Platform Solution Compare](skills/technology/power-platform-solution-compare/SKILL.md) | Compara dois exports de solução e gera relatório de mudanças e riscos. | Antes de importar ou promover uma solução entre ambientes. | 1.0.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/alm-and-versioning/power-platform-solution-compare-v1.0.0.zip)** |

<details>
<summary>Detalhes: Copilot Studio Workflow (FastTrack)</summary>

- **Tipo:** Adaptação (referência documental)
- **Autoria e licença:** Microsoft FastTrack, MIT ([fonte oficial](https://github.com/microsoft/FastTrack/tree/542095c64d0ec6fb56b989554918a46c3e850a2c/copilot-agent-samples/github-copilot-skills/copilot-studio-workflow))
- **Dependências:** Nenhuma. Scripts e pac não incluídos.
- **Validação:** Instalada no ChatGPT; uso não testado.
- **Exemplo de pedido:** “Que passos sigo para trazer alterações da nuvem sem levar URLs de ambiente para o Git?”
- **Arquivos-fonte:** [skills/technology/copilot-studio-workflow-referencia](skills/technology/copilot-studio-workflow-referencia)

</details>

<details>
<summary>Detalhes: Power Platform Solution Compare</summary>

- **Tipo:** Externa
- **Autoria e licença:** Arindam Choudhury (comunidade, galeria CAT Agent Skills), MIT ([fonte oficial](https://github.com/microsoft/cat-agent-skills/tree/07b5cd188f605841d3cf64bf9fa1e17ed1a0e584/submissions/power-platform-solution-compare))
- **Dependências:** Python 3 (só biblioteca padrão) e execução de código na IA.
- **Validação:** Script testado localmente com pacotes sintéticos; instalada no ChatGPT, uso não testado.
- **Exemplo de pedido:** “Compare estes dois exports da solução e diga o que pode quebrar na importação.”
- **Arquivos-fonte:** [skills/technology/power-platform-solution-compare](skills/technology/power-platform-solution-compare)
- **Atenção (Claude):** Descrição acima de 200 caracteres: o claude.ai pode recusar o upload.

</details>

### Contexto e continuidade de projetos

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Project Context](skills/universal/project-context/SKILL.md) | Contexto persistente modular, retomada seletiva e detecção de mudanças. | Ao iniciar ou retomar projetos e manter contexto entre sessões. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/project-context/project-context-v0.1.0.zip)** |

<details>
<summary>Detalhes: Project Context</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Skill Engineering Lab, Autoria própria; licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/universal/project-context))
- **Dependências:** Python 3.10+ e execução local; Git opcional. Escreve apenas contexto do projeto.
- **Validação:** Em avaliação: testes locais e sessões simuladas com/sem Git; sem homologação ou teste independente de modelo.
- **Exemplo de pedido:** “Use $project-context para retomar o projeto, verificar alterações e consultar apenas os módulos relevantes.”
- **Arquivos-fonte:** [skills/universal/project-context](skills/universal/project-context)

</details>

<!-- catalogo:fim -->

## Candidatas em estudo

### Project Context — em avaliação (0.1.0)

Pedido explícito de 17/12/2026: manter contexto persistente entre sessões, com
retomada seletiva e atualização incremental. Recorrência: cada nova sessão e
mudança relevante. Abrangência: software, dados, APIs e artefatos exportados de
Power Platform e agentes. Consolida as candidatas `project-discovery` e
`context-management` para este objetivo; `AGENTS.md` apenas aciona o procedimento,
não armazena o contexto inteiro. Benefício esperado: reduzir arquivos e texto
carregados pelo modelo, preservando validação nas fontes. Medição e limites em
`evaluations/results/project-context.md`. Não homologada para produção.

| Skill | Categoria | Estado | Necessidade e sobreposição |
| --- | --- | --- | --- |
| project-discovery | universal | consolidada | Inicialização e descoberta cobertas por project-context; evitar skill duplicada. |
| implementation-planning | universal | candidata | Planejar mudanças complexas; comparar com capacidade nativa do agente. |
| root-cause-analysis | universal | candidata | Diagnóstico recorrente; medir ganho sobre investigação comum. |
| code-review | universal | candidata | Revisão sistemática; avaliar duplicação com revisores existentes. |
| testing-validation | universal | candidata | Escolha de testes proporcionais; avaliar ativação precisa. |
| security-review | universal | candidata | Revisão especializada quando solicitada; risco de acionamento excessivo. |
| technical-documentation | universal | candidata | Documentação recorrente; evitar regras genéricas. |
| context-management | meta | consolidada | Continuidade implementada em project-context universal; AGENTS.md apenas aciona o método. |
| performance-optimization | technological | candidata | Requer escopo por tecnologia antes de desenvolver. |
| dependency-audit | technological | candidata | Requer ecossistema e ferramentas definidos. |
| git-workflow | universal | candidata | Fluxo de versionamento; testar se instruções locais bastam. |
| release-readiness | universal | candidata | Critérios de entrega; avaliar recorrência. |

Estados: candidata, em desenvolvimento, em avaliação, homologada, descontinuada. Nenhuma candidata implica autorização para instalação. As categorias são universal, tecnológica, domínio e meta (`docs/architecture.md`).
