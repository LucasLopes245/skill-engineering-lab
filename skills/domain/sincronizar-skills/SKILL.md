---
name: sincronizar-skills
description: Sincronizar manualmente a biblioteca C:\Codex\Skills com OneDrive\Codex\Skills, preservando cópias anteriores, detectando divergências e sem propagar exclusões automaticamente.
---

# Sincronizar skills

Use esta skill quando Thiago pedir para enviar ao OneDrive as alterações feitas neste desktop ou puxar as skills do OneDrive em outro desktop.

## Estrutura

- Biblioteca de trabalho local: `C:\Codex\Skills`.
- Biblioteca central do OneDrive: `C:\Users\Thiago\OneDrive - Qualificar TI\Codex\Skills`.
- Histórico de cópias anteriores: `C:\Users\Thiago\OneDrive - Qualificar TI\Codex\_historico`.
- Descoberta pelo Codex: `C:\Users\Thiago\.agents\skills`. Cada skill deve ser uma junction para a pasta correspondente em `C:\Codex\Skills`. Essas referências não são uma segunda cópia dos pacotes.

A pasta central do OneDrive é replicada entre computadores pelo cliente OneDrive. Esta skill compara essa pasta com `C:\Codex\Skills` no computador em que for acionada. Não sincronize outras configurações, conversas, caches ou pastas fora desses diretórios.

## Comandos e comportamento

Interprete “atualizar/publicar no OneDrive” como `Push` (local para OneDrive) e “puxar/baixar do OneDrive” como `Pull` (OneDrive para local). Se a direção não estiver clara, pergunte antes de executar. A solicitação explícita de sincronização autoriza aplicar alterações sem conflito; não peça confirmação redundante.

Antes de executar, confirme que o cliente OneDrive terminou a sincronização desta pasta. Use `scripts/sync_skills.ps1` com o modo correspondente. Apresente o resultado da comparação e o resultado final, incluindo skills novas, atualizadas, conflitos, exclusões pendentes e cópias de segurança criadas.

O script compara o SHA-256 de cada arquivo dentro de pastas que contêm `SKILL.md`. Uma linha de base por computador, em `Codex\.sync-state\<NOME-DO-COMPUTADOR>.json`, permite distinguir alterações feitas localmente, no OneDrive ou nos dois lados. Cada desktop mantém sua própria linha de base para que um novo computador possa importar a biblioteca sem ser confundido com uma exclusão.

- Em `Push`, publique arquivos novos ou alterados localmente somente quando o destino remoto ainda corresponder à última linha de base deste computador.
- Em `Pull`, traga arquivos novos ou alterados no OneDrive somente quando a cópia local ainda corresponder à última linha de base deste computador.
- Antes de substituir conteúdo, o script arquiva a pasta inteira da skill de destino em `Codex\_historico\<data-hora>_<computador>\<direção>\<skill>`. Cópias anteriores não são removidas automaticamente.
- Se a mesma skill tiver conflito, alteração na direção oposta à solicitada ou exclusão pendente, não atualize parcialmente essa skill. Preserve os dois lados, relate os arquivos envolvidos e peça uma decisão.
- Nunca propague uma exclusão automaticamente. Arquivos removidos de um lado continuam preservados no outro e são reportados como pendência. Só trate a exclusão após instrução explícita do usuário; faça backup antes.
- Não substitua silenciosamente pastas de mesmo nome que não sejam skills válidas. Não apague nem renomeie arquivos fora do escopo.

## Primeira execução em cada computador

O primeiro `Push` neste desktop encontrará os quatro pacotes já iguais e poderá criar a linha de base local sem copiar arquivos. Em um computador novo, se `C:\Codex\Skills` estiver vazio, um `Pull` pode importar a biblioteca e estabelecer a linha de base. Se houver conteúdo local e OneDrive diferentes sem linha de base, não escolha um lado automaticamente: apresente as diferenças e pergunte se deve preservar a pasta local em backup e inicializar a partir do OneDrive ou se deve fazer outra reconciliação.

Para usar esta skill pela primeira vez em um desktop onde ela ainda não aparece na lista de skills, peça ao Codex para ler este `SKILL.md` diretamente pela pasta já sincronizada do OneDrive e executar `scripts/register_sync_skill.ps1`. O registro instala a própria skill em `C:\Codex\Skills` e cria sua referência em `.agents\skills`; depois disso, acione `$sincronizar-skills` normalmente para puxar o restante.

Ao concluir uma operação, confira ou crie as referências em `.agents\skills` para as skills locais. Se uma referência existente tiver conteúdo diferente do pacote local, não a substitua; explique a divergência e peça orientação.

## Inicialização da linha de base

Se ainda não houver linha de base para este computador, o script só inicializa sem perguntar quando os diretórios estão iguais. Na primeira importação de uma biblioteca vazia, pode copiar do lado explicitamente solicitado. Se ambos os lados tiverem conteúdo diferente, não sobrescreve. O usuário decide a direção inicial depois de ver o relatório.

Se uma linha de base estiver ilegível, pertencer a outro computador ou tiver versão de esquema desconhecida, pare sem alterações e relate o problema. Não invente uma linha de base para forçar a sincronização.
