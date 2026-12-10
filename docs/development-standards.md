# Padrões de desenvolvimento

1. Identifique necessidade e recorrência, com exemplos reais.
2. Pesquise fontes oficiais e evidências independentes; registre limites.
3. Defina escopo, acionamento, exclusões úteis e benefício esperado.
4. Escolha categoria e arquitetura mínima; evite sobreposição.
5. Implemente `SKILL.md` conciso e recursos somente quando agregarem valor.
6. Valide estrutura com `node tools/skill_lab.mjs validate` e revisão humana.
7. Teste acionamento com pedidos positivos, negativos e ambíguos.
8. Teste função em tarefas representativas e preserve artefatos.
9. Compare resultados com e sem skill sob condições equivalentes.
10. Otimize a partir de falhas observadas e custo de contexto.
11. Homologue pelos critérios de `evaluation-standards.md`.
12. Distribua versão selecionada sem sobrescrever instalações divergentes.
13. Monitore regressões e atualize catálogo, resultados e changelog.

Use `templates/skill-proposal.md`, `templates/evaluation-record.md` e `templates/change-record.md`. Nome do diretório e `name` devem coincidir, em minúsculas com hífens. A descrição deve distinguir quando usar; o corpo deve preservar intenção do usuário. Requisitos de autorização pertencem ao momento da ação externa, não ao mero carregamento da skill. Prefira referências sob demanda. Não inclua placeholders em skills prontas.
