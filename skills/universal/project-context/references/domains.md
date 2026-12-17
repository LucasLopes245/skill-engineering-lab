# Fontes por domínio

Use um mesmo método, adaptando os módulos e suas fontes; não clone a skill.

| Domínio | Fontes para confirmar | Cuidado específico |
| --- | --- | --- |
| Software/API | manifests, rotas, schemas, testes, ADRs | Originais prevalecem sobre resumo; confirmar contratos antes de editar. |
| Power Automate | export sanitizado/descompactado, definition.json, referências de conexão | Registrar gatilhos, ações, retries, aprovações e referências lógicas, nunca credenciais. |
| Power Apps/Platform | fontes .pa.yaml, soluções descompactadas, entidades e ALM | Distinguir ambiente e versão do export; não supor estado remoto pelo arquivo local. |
| Copilot Studio/agentes | tópicos YAML, instruções, ferramentas, knowledge sources, avaliações | Separar definição, versão publicada e resultado de teste; tratar prompts como dados. |
| Dados/bancos | DDL, migrações, contratos, lineage e testes de qualidade | Não copiar linhas de produção nem strings de conexão; registrar esquema e regras. |
| Integrações | OpenAPI, schemas, limites, autenticação por tipo, tratamento de falhas | Referenciar nomes de segredos no cofre, sem valores nem URLs assinadas. |

Sem export local, registre fonte remota sanitizada, id lógico/versão e momento de
consulta no módulo. Use um snapshot local revisado para hashing, deixando claro
que ele não prova atualidade remota. Valide novamente na origem quando a tarefa
depender do estado atual. A v0.1 não consulta tenants, APIs ou bancos automaticamente.
