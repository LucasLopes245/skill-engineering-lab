# 🧩 Biblioteca de Competências da equipe de Automação

Encontre uma competência pela finalidade, baixe o ZIP e instale na sua IA. **Não precisa saber Git nem programar.**

**[1. Escolher](#-catálogo)** · **[2. Instalar](#-como-instalar)** · **[3. Usar](#-como-utilizar)** · **[Contribuir](#-como-contribuir)**

## Sobre

Este repositório reúne *Agent Skills* úteis para o dia a dia: Power Automate, Copilot Studio, Power Apps e Dataverse.

Uma **Agent Skill** é uma pasta com um arquivo `SKILL.md` (instruções) e, às vezes, material de referência. A IA consulta esse material quando o assunto aparece. Na prática: menos explicação repetida no prompt, respostas com o mesmo método entre pessoas e conhecimento que não se perde.

| Termo | O que é | Age em sistemas? |
| --- | --- | --- |
| **Skill** | Instruções e referências que a IA lê | Não por si só |
| **Plugin** | Pacote que pode juntar skills, MCPs, agentes e scripts | Depende do conteúdo |
| **MCP** | Conector que dá ferramentas à IA (ex.: ler documentação, operar um ambiente) | Sim |
| **CLI** | Programa de linha de comando (ex.: `pac`) | Sim |

> [!IMPORTANT]
> Os ZIPs não fornecem credenciais nem acesso a ambientes. Algumas skills incluem scripts locais: `project-context` grava contexto no projeto e Solution Compare compara arquivos; confira as dependências de cada uma. Nenhuma competência está **homologada**; confira as respostas antes de usar em produção. Várias são adaptações de material da Microsoft e **não são produtos oficiais**.

## 📚 Catálogo

Clique em **⬇ ZIP** para baixar. Conferência opcional: [`packages/SHA256SUMS.txt`](packages/SHA256SUMS.txt). Versões anteriores: [Releases](https://github.com/LucasLopes245/skill-engineering-lab/releases).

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
| Registro de reuniões | — | — | — | 🟢 | — |
| Documentação técnica | — | — | — | 🟢 | — |
| Levantamento de requisitos | — | — | — | 🟢 | — |
| Engenharia Power Automate QTI | — | — | — | 🟢 | — |
| Sincronização de skills | — | — | — | 🟢 | — |
| Termo de abertura de projeto | — | — | — | 🟢 | — |
| Triagem de projetos | — | — | — | 🟢 | — |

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

### Fluxos e documentação Qualificar TI

| Competência | Para que serve | Quando usar | Versão | Baixar |
| --- | --- | --- | --- | --- |
| [Registro de reuniões](skills/domain/ata-reuniao/SKILL.md) | Registro de reuniões | Ao solicitar registro de reuniões. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/qti-workflows/ata-reuniao-v0.1.0.zip)** |
| [Documentação técnica](skills/domain/documentacao-tecnica/SKILL.md) | Documentação técnica | Ao solicitar documentação técnica. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/qti-workflows/documentacao-tecnica-v0.1.0.zip)** |
| [Levantamento de requisitos](skills/domain/levantamento-requisitos/SKILL.md) | Levantamento de requisitos | Ao solicitar levantamento de requisitos. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/qti-workflows/levantamento-requisitos-v0.1.0.zip)** |
| [Engenharia Power Automate QTI](skills/domain/qti-power-automate-engineering/SKILL.md) | Engenharia Power Automate QTI | Ao solicitar engenharia power automate qti. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/qti-workflows/qti-power-automate-engineering-v0.1.0.zip)** |
| [Sincronização de skills](skills/domain/sincronizar-skills/SKILL.md) | Sincronização de skills | Ao solicitar sincronização de skills. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/qti-workflows/sincronizar-skills-v0.1.0.zip)** |
| [Termo de abertura de projeto](skills/domain/tap-projeto/SKILL.md) | Termo de abertura de projeto | Ao solicitar termo de abertura de projeto. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/qti-workflows/tap-projeto-v0.1.0.zip)** |
| [Triagem de projetos](skills/domain/triagem-projetos/SKILL.md) | Triagem de projetos | Ao solicitar triagem de projetos. | 0.1.0 | **[⬇ ZIP](https://github.com/LucasLopes245/skill-engineering-lab/raw/main/packages/qti-workflows/triagem-projetos-v0.1.0.zip)** |

<details>
<summary>Detalhes: Registro de reuniões</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Qualificar TI, Licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/domain/ata-reuniao))
- **Dependências:** Consulte SKILL.md.
- **Validação:** Importada de biblioteca existente; avaliação independente não realizada.
- **Exemplo de pedido:** “Use a skill ata-reuniao.”
- **Arquivos-fonte:** [skills/domain/ata-reuniao](skills/domain/ata-reuniao)

</details>

<details>
<summary>Detalhes: Documentação técnica</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Qualificar TI, Licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/domain/documentacao-tecnica))
- **Dependências:** Consulte SKILL.md.
- **Validação:** Importada de biblioteca existente; avaliação independente não realizada.
- **Exemplo de pedido:** “Use a skill documentacao-tecnica.”
- **Arquivos-fonte:** [skills/domain/documentacao-tecnica](skills/domain/documentacao-tecnica)

</details>

<details>
<summary>Detalhes: Levantamento de requisitos</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Qualificar TI, Licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/domain/levantamento-requisitos))
- **Dependências:** Consulte SKILL.md.
- **Validação:** Importada de biblioteca existente; avaliação independente não realizada.
- **Exemplo de pedido:** “Use a skill levantamento-requisitos.”
- **Arquivos-fonte:** [skills/domain/levantamento-requisitos](skills/domain/levantamento-requisitos)

</details>

<details>
<summary>Detalhes: Engenharia Power Automate QTI</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Qualificar TI, Licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/domain/qti-power-automate-engineering))
- **Dependências:** Consulte SKILL.md.
- **Validação:** Importada de biblioteca existente; avaliação independente não realizada.
- **Exemplo de pedido:** “Use a skill qti-power-automate-engineering.”
- **Arquivos-fonte:** [skills/domain/qti-power-automate-engineering](skills/domain/qti-power-automate-engineering)

</details>

<details>
<summary>Detalhes: Sincronização de skills</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Qualificar TI, Licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/domain/sincronizar-skills))
- **Dependências:** Consulte SKILL.md.
- **Validação:** Importada de biblioteca existente; avaliação independente não realizada.
- **Exemplo de pedido:** “Use a skill sincronizar-skills.”
- **Arquivos-fonte:** [skills/domain/sincronizar-skills](skills/domain/sincronizar-skills)

</details>

<details>
<summary>Detalhes: Termo de abertura de projeto</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Qualificar TI, Licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/domain/tap-projeto))
- **Dependências:** Consulte SKILL.md.
- **Validação:** Importada de biblioteca existente; avaliação independente não realizada.
- **Exemplo de pedido:** “Use a skill tap-projeto.”
- **Arquivos-fonte:** [skills/domain/tap-projeto](skills/domain/tap-projeto)

</details>

<details>
<summary>Detalhes: Triagem de projetos</summary>

- **Tipo:** Própria da equipe
- **Autoria e licença:** Qualificar TI, Licença de redistribuição não definida ([fonte oficial](https://github.com/LucasLopes245/skill-engineering-lab/tree/main/skills/domain/triagem-projetos))
- **Dependências:** Consulte SKILL.md.
- **Validação:** Importada de biblioteca existente; avaliação independente não realizada.
- **Exemplo de pedido:** “Use a skill triagem-projetos.”
- **Arquivos-fonte:** [skills/domain/triagem-projetos](skills/domain/triagem-projetos)

</details>

<!-- catalogo:fim -->

A skill própria `project-context` foi publicada a pedido do responsável pelo repositório. Está em avaliação; documentação e testes em [Skill Lab](docs/skill-lab.md). Outros conteúdos próprios continuam sujeitos à revisão de divulgação.

## 🔌 Plugins e ferramentas (versão completa, com ações)

Para quem usa Claude Code e quer as ferramentas originais, instale pela fonte oficial. Eles podem **agir em ambientes reais** depois de autenticados: leia a documentação e não conecte produção sem autorização.

| Ferramenta | Instalação (dentro do Claude Code) | Documentação |
| --- | --- | --- |
| Power Automate | `/plugin marketplace add microsoft/power-platform-skills` e depois `/plugin install power-automate@power-platform-skills` | [microsoft/power-platform-skills](https://github.com/microsoft/power-platform-skills) |
| Canvas Apps | mesmo marketplace, `/plugin install canvas-apps@power-platform-skills` | idem |
| Dataverse | `/plugin install dataverse@claude-plugins-official` | [microsoft/Dataverse-skills](https://github.com/microsoft/Dataverse-skills) |
| Eval Guide | `/plugin marketplace add microsoft/eval-guide`, `/plugin install eval-guide@eval-guide` | [microsoft/eval-guide](https://github.com/microsoft/eval-guide) |
| Copilot Studio (agentes Classic) | `/plugin marketplace add microsoft/skills-for-copilot-studio`, `/plugin install copilot-studio@skills-for-copilot-studio` | [microsoft/skills-for-copilot-studio](https://github.com/microsoft/skills-for-copilot-studio) |
| Copilot Studio (GHCP Harness) | `/plugin marketplace add microsoft/copilot-studio-plugin`, `/plugin install mcs-assistant@copilot-studio-plugin` | [microsoft/copilot-studio-plugin](https://github.com/microsoft/copilot-studio-plugin) |
| Microsoft Learn MCP | `/plugin install microsoft-docs@claude-plugins-official` | [MicrosoftDocs/mcp](https://github.com/MicrosoftDocs/mcp) |
| Power Platform CLI (`pac`) | instalador oficial | [documentação](https://learn.microsoft.com/power-platform/developer/cli/introduction) |

## 📥 Como instalar

Baixe o ZIP no catálogo. **Só extraia quando o guia da sua IA pedir.** As telas mudam; em caso de diferença, vale a documentação oficial (consultada em 16/12/2026).

<details><summary><b>ChatGPT</b></summary>

1. Barra lateral **Plugins** → aba **Competências (Skills)** → **Adicionar** → **Carregar do computador**.
2. Envie o ZIP sem extrair e aguarde a verificação.

A [documentação](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) cita planos Business, Enterprise, Healthcare e Edu. Em teste de 15/12/2026 a opção também apareceu em uma conta Plus, o que pode mudar. Em workspaces, o administrador pode bloquear o envio. Para usar, escolha a competência na conversa (**Experimentar numa conversa**, ou `@` e o nome). Nos testes, apenas citar o nome em um chat comum **não** a carregou.
</details>

<details><summary><b>Claude (claude.ai e desktop)</b></summary>

1. Ative a execução de código. Em Team e Enterprise, o responsável precisa habilitar Skills.
2. **Customize → Skills** (ou **Plugins**) → **Adicionar** → **Upload**.
3. Envie o ZIP sem extrair (a pasta da skill já está na raiz).

[Como usar Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Como criar](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills). O artigo de criação limita a descrição a 200 caracteres; a Solution Compare passa disso e pode ser recusada.
</details>

<details><summary><b>Claude Code</b></summary>

1. Clique com o botão direito no ZIP → **Extrair tudo**.
2. Copie a pasta extraída (a que contém `SKILL.md`) para `%USERPROFILE%\.claude\skills\` (todos os projetos) ou `.claude\skills\` (um projeto).
3. Use `/nome-da-competencia` no início do pedido. [Documentação](https://code.claude.com/docs/en/skills).
</details>

<details><summary><b>Codex</b></summary>

1. Extraia o ZIP.
2. Copie a pasta para `%USERPROFILE%\.agents\skills\` ou `.agents\skills\` do repositório.
3. Digite `$nome-da-competencia` ou use `/skills`. [Documentação](https://learn.chatgpt.com/docs/build-skills).
</details>

<details><summary><b>Microsoft Copilot Studio</b></summary>

Vale **somente** para agentes criados com o *Microsoft Copilot harness* (experiência nova). Agentes Classic não aceitam este formato.

1. Abra o agente → **Build** → **Skills** → **Add skill** → **Upload a skill**.
2. Envie o ZIP. [Documentação](https://learn.microsoft.com/microsoft-copilot-studio/agents-experience/skills-add-existing).

Usar e testar esses agentes **pode consumir Copilot Credits**. Não testamos o envio; se o ZIP for recusado, compacte o *conteúdo* da pasta para que `SKILL.md` fique na raiz.
</details>

## 💬 Como utilizar

- **Ativação automática:** a IA decide pela descrição da competência. Não é garantida.
- **Seleção explícita (recomendada):** `/nome` no Claude Code, `$nome` no Codex, `@` ou "Experimentar numa conversa" no ChatGPT; no claude.ai, peça pelo nome ("Use a skill dataverse-referencia…").
- **Combinar:** peça as duas e diga a ordem. Ex.: "Use a Solution Compare para analisar os exports e depois a Copilot Studio Workflow para planejar a publicação."
- **Conferir se carregou:** procure a indicação de skill na resposta ou pergunte *"Qual skill você carregou e qual arquivo de referência consultou?"*. Se disser "nenhuma", selecione manualmente. A resposta da IA é indício, não prova.

> Nunca cole senhas, tokens, dados de clientes ou exports corporativos em uma IA sem autorização.

Exemplos de pedidos estão nos **Detalhes** de cada item do catálogo.

## 🤝 Como contribuir

Antes de tudo: este repositório é **público**. Não envie material da empresa ou de clientes, credenciais, nem conteúdo de terceiros sem licença.

1. Adicione ou altere os arquivos em `skills/<universal|technology|domain|meta>/<nome>/` (pasta com o mesmo `name` do `SKILL.md`; terceiros exigem `LICENSE`).
2. Registre ou atualize a entrada em [`skills/catalog.json`](skills/catalog.json). **Mudou o conteúdo, mude a versão.** `"distribute": false` mantém fora dos pacotes.
3. Valide: `node tools/skill_lab.mjs validate` e `node tools/build_packages.mjs --lint` (ou abra um Pull Request: a validação roda sozinha).
4. Ao chegar na `main`, o GitHub Actions gera o ZIP, atualiza este catálogo e cria a Release.

Detalhes em [docs/packaging.md](docs/packaging.md), [governança](docs/governance.md) e [padrões](docs/development-standards.md). Ciclo de avaliação em [docs/evaluation-standards.md](docs/evaluation-standards.md).
