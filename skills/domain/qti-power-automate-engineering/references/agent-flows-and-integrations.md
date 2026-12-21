# Agent Flows, Power Apps e integrações

## Agent Flows no Copilot Studio
- [Doc] Para ser usado como ferramenta: gatilho **When an agent calls the flow**, ação **Respond to the agent**, fluxo em Solution, publicado e adicionado ao agente.
- [Doc] Agent flows são cobrados por uso no Copilot Studio; não são direito incluído no Power Automate.

### Tempo de resposta (agente chamando o fluxo como ferramenta)
- [Doc] Padrão: responder em até **100 segundos**, com **Asynchronous response** = **Off** em **Respond to the agent > Settings > Networking**. Ligar a resposta assíncrona **não** é alternativa para ferramenta de agente. Ao estourar: `FlowActionTimedOut`.
- [Doc] Ações demoradas podem ficar **depois** de **Respond to the agent**; continuam até o limite de 30 dias da execução. A resposta não conterá o resultado delas.
- [Doc, **prévia**] **Express mode** descreve janela de dois minutos. Requer plano Copilot Studio no fluxo e ambiente na nova infraestrutura; limita, entre outros, 100 ações por execução, 100 itens em loop, 100 iterações em `Do until`, 64 KB por resposta de ação, e não aceita `Delay` nem ações webhook. Prévia não é indicada para produção: não proponha sem o usuário confirmar disponibilidade.
- A página de express mode cita dois minutos como padrão e as demais citam 100 segundos: projete para **100**.
- Esses itens referem-se ao harness padrão (agent flows clássicos); não presuma o mesmo em outras experiências.
- [Rec] Para trabalho longo: validar, registrar o pedido, responder com um protocolo, processar depois da resposta e informar o resultado por notificação ou por um segundo fluxo de consulta. Não foi encontrado padrão oficial para devolver o resultado à conversa.

- "Não aparece no agente": verifique tipo de gatilho e resposta, Solution, ambiente, publicação e vínculo. Menus mudam: confirme na tela do usuário.
- [Rec] Comece com um fluxo mínimo (uma entrada, uma saída) antes das integrações.

## Contrato entre agente e fluxo [Rec]
- Separe localizar a entidade (candidatos, confirmação) de consultar os dados. Use IDs, não títulos.
- Valide parâmetros no fluxo, mesmo que o agente já tenha validado.
- Resposta com `status` (`ok`, `partial`, `error`), dados, `complete`, `omittedCount` (nulo se desconhecido), `warnings` e identificador de correlação. Erro nunca vira lista vazia de sucesso.
- Serialize uma vez e interprete uma vez; não monte JSON concatenando texto.
- Reutilize um resultado já obtido enquanto parâmetros e frescor permitirem; consulte de novo quando mudarem.
- Cálculos e regras de elegibilidade ficam no fluxo, não na interpretação do modelo.

## Power Apps [Rec]
- Trate o resultado de `Patch` (`IfError`) e use `OnSuccess`/`OnFailure` de `SubmitForm`; não informe sucesso nem dispare efeito antes de a gravação terminar.
- Avisos de delegação indicam resultados possivelmente incompletos: teste acima do limite de linhas.
- A interface não é controle de segurança.

## Azure, Graph e serviços externos [Rec]
- Contrato explícito de entrada e saída; guarde o ID do job.
- Job `Completed` não prova efeito: leia o resultado estruturado e verifique o estado no destino.
- Simulação (preview, diagnóstico) não é execução; compare o modo com o valor exato esperado.
- Código HTTP isolado (por exemplo, 404) não prova a causa.
- Permissões e escopos: confirme na documentação do endpoint antes de orientar concessão. Esta skill não fornece scripts administrativos.
- Conectores premium, HTTP e desktop flows dependem de licença e DLP: confirme antes de propor.

## Fontes (10/12/2026)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/flow-agent
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/flows-faqs
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-flow-create
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/agent-flow-express-mode
- https://learn.microsoft.com/en-us/troubleshoot/power-platform/copilot-studio/authoring/error-codes
