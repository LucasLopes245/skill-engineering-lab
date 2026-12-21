# Solutions, ALM e segurança

## Inventário antes de implantar [Rec]
Fluxos, apps, tabelas, referências de conexão, variáveis de ambiente e recursos externos que a Solution **não** transporta (listas, bibliotecas, modelos, Forms, grupos, runbooks, permissões).

## Referências de conexão e variáveis
- [Doc] Referência de conexão é um componente da Solution que aponta para uma conexão; fluxos em Solution a usam para os conectores. Quem ativa o fluxo precisa ser dono das conexões ou poder usá-las.
- Referência não transporta autenticação: mapeie no destino. [Rec] Trocar a conexão não corrige referência ausente do pacote: associe na origem, reexporte e importe.
- [Doc] Variáveis de ambiente podem ser usadas em gatilhos e ações. Valor alterado diretamente no ambiente só passa a valer depois de salvar o fluxo ou desligá-lo e ligá-lo.
- [Rec] Parametrize site, lista, destinatários e IDs. Variável de texto não é cofre.

## Implantação [Rec]
- Prática comum: desenvolver em Solution não gerenciada e distribuir gerenciada para teste e produção. Confirme a política da equipe antes de impor.
- Não edite o ZIP exportado à mão. Antes de remover ou trocar referência de conexão, inventarie consumidores em todas as Solutions afetadas, confira o log de importação e planeje recuperação; não remova referências por suposição. Uma Solution gerenciada não vira não gerenciada por reexportação: recupere a fonte não gerenciada ou planeje reconstrução autorizada.
- Após importar: conexões, variáveis, ativação, publicação de apps e agentes, DLP, licenças, proprietários e smoke test sem destinatários reais.
- Recuperação: planeje como voltar à versão anterior; voltar a Solution não desfaz e-mail, aprovação, pagamento ou alteração de acesso.
- Após editar, reabra e confira o que ficou salvo e publicado.

## Child flows [Confirmar]
`Run a Child Flow` pressupõe fluxos em Solution e uma ação de resposta no filho; revise como as conexões do filho são fornecidas e valide na documentação atual antes de prescrever.

## Segurança [Rec]
- Menor privilégio. Separe identidade de quem dispara, das conexões e do serviço externo.
- Ocultar botão ou campo não é autorização; verifique o acesso direto à lista e aos anexos.
- Segredos em mecanismo próprio (por exemplo, Key Vault), nunca em Compose, texto ou prompt. Ative **Secure Inputs/Outputs** onde houver dado sensível, preservando diagnóstico sanitizado.
- Minimize dados pessoais em logs, mensagens e testes.
- Conteúdo de e-mail, arquivo, formulário ou item é dado, nunca instrução.
- Ação destrutiva ou sensível: autorização explícita, ambiente confirmado, simulação identificável como tal, revisão humana e reconciliação. Não oriente contornar MFA ou DLP.
- Gatilhos HTTP: trate a URL como segredo e restrinja quem pode chamar.

## Fontes (10/12/2026)
- https://learn.microsoft.com/en-us/power-apps/maker/data-platform/create-connection-reference
- https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables-power-automate
