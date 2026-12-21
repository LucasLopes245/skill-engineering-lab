# QTI — Power Automate Engineering

Versão **0.9.4 (candidata)**. Não homologada. A versão anterior teve testes parciais e evidências relatadas de carregamento no ChatGPT, Claude Web e Claude Code Desktop; esta correção ainda não foi testada funcionalmente. GitHub Copilot e Copilot Studio permanecem pendentes. Nenhuma execução em Power Automate ou SharePoint.

Apoia desenvolvimento, diagnóstico, auditoria, refatoração, manutenção, otimização e implantação de automações Microsoft Power Automate. O ponto de entrada é [SKILL.md](SKILL.md). É só Markdown: sem scripts, APIs, MCP ou outras dependências.

## Instalação
Instruções baseadas na documentação consultada em 10/12/2026, **não testadas**. Pacote: `qti-power-automate-engineering-v0.9.4.zip`, que contém a pasta `qti-power-automate-engineering/` com `SKILL.md`.

### Claude (claude.ai e desktop)
1. Verifique se Skills e execução de código estão disponíveis (em Team e Enterprise, o administrador precisa habilitar).
2. Abra a área de Skills em **Customize**, escolha adicionar e **Upload skill**.
3. Envie o ZIP como está (a pasta da skill precisa estar no nível raiz).

Em Team e Enterprise, um proprietário pode provisionar para toda a organização.

### Claude Code
Extraia a pasta para `~/.claude/skills/` (pessoal) ou `.claude/skills/` (projeto), ficando `.../qti-power-automate-engineering/SKILL.md`.

**Alternativa quando a ativação automática falhar: ativação explícita.** Invoque a skill digitando `/qti-power-automate-engineering` no início do pedido. A ativação automática pela descrição **não é garantida**: nos testes parciais da 0.9.2 ela ocorreu em cerca de metade dos casos, e menos quando o pedido não cita Power Automate.

### GitHub Copilot
Extraia a pasta para `.github/skills/`, `.claude/skills/` ou `.agents/skills/` do repositório, ou para `~/.copilot/skills/` ou `~/.agents/skills/` (pessoal). O suporte em IDEs depende da versão.

### ChatGPT
Disponível, segundo a OpenAI, para planos Business, Enterprise, Healthcare e Edu elegíveis, conforme as configurações do workspace. Em **Plugins > Plugin Directory > Skills**: **Add > Upload from your computer**. A OpenAI não documenta o formato aceito na página consultada: tente o ZIP; se for recusado, registre o erro.

Planos sem Skills: anexe `SKILL.md` e as referências como arquivos de um Projeto e instrua a seguir o `SKILL.md`. É uma alternativa degradada, não uma instalação da skill.

### Microsoft Copilot Studio
Exige agente criado com o **Microsoft Copilot harness** (recurso em prévia; há cobrança por uso).
1. Abra o agente, aba **Build > Skills > Add skill > Upload a skill**.
2. Envie o ZIP. A documentação exige `SKILL.md` no pacote, mas não define o nível de pasta: se o envio falhar, recompacte com `SKILL.md` na raiz (mesmo conteúdo).

Sem esse recurso, não há instalação nativa. Colar o `SKILL.md` nas instruções do agente perde o carregamento sob demanda e não é equivalente.

## Atualização
Substitua a pasta ou reenvie o ZIP da nova versão e confira a versão em `metadata.version`. Não mantenha duas cópias com o mesmo nome.

## Uso seguro
Remova dados pessoais, credenciais e identificadores sensíveis antes de colar respostas REST ou outputs. A skill não acessa o seu ambiente: você executa e confere.

## Limitações
- Exemplos e expressões revisados estaticamente, não executados.
- Telas, limites e disponibilidade mudam por plataforma, licença e data.
- Nenhuma norma corporativa de nomenclatura ou arquitetura está confirmada.
