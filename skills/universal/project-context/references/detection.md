# Detecção, identidade e limites

`config.json` define esquema 1, exclusões, tamanho máximo (2 MB por arquivo) e
módulos. Cada módulo tem `level` (2/3), `keywords`, `sources` (globs relativos
com `/`) e `depends_on` (ids). Mapeie fontes que sustentam alegações e fontes
capazes de invalidá-las; o script não infere grafo de imports nem semântica.

`manifest.json` mantém identidade/raiz, revisão, inventário de SHA-256 e
size/mtime_ns/ctime_ns, baseline e digest por módulo, baseline do resumo e último
HEAD Git. Não carregue esse arquivo integralmente no modelo. `history/` contém
eventos pequenos; consulte apenas quando a tarefa pedir auditoria.

Git fornece listagem de arquivos rastreados e novos não ignorados; diffs staged
e unstaged forçam rehash. Sem Git, os.walk enumera fontes elegíveis. Arquivos
inalterados reutilizam hashes no modo rápido. Datas sozinhas não bastam; `validate`
e `--strict` recalculam tudo, detectando mudanças que preservem tamanho/datas.
Arquivos removidos/renomeados aparecem como diferença; novos arquivos sem módulo
aparecem como lacuna. Mudanças apenas no histórico Git não invalidam texto idêntico.

O modo rápido não detecta adversários que preservem toda a metadata e escapem
do Git; use estrito em mudanças de branch, restauração, cópia ou suspeita de deriva.
Ele enumera o projeto a cada execução (O(n)) e verifica integridade dos documentos
de contexto, mas não envia suas informações completas ao modelo. `update` tem
custo de hashing O(bytes) para garantir consistência antes de confirmar baselines.
Não há promessa de economia de I/O em validação estrita, só de leitura semântica.

Por padrão ficam fora: diretórios gerados, skills instaladas, `.project-context`,
arquivos com nomes de segredo, arquivos grandes e globs do config. A filtragem
de nomes não inspeciona segredos em arquivos comuns; hashes não copiam conteúdo.
Textos persistidos passam por detector heurístico; revisão humana/agentiva segue
necessária. Arquivos ignorados, submódulos Git e serviços remotos não têm cobertura
automática: documente as limitações, exporte fontes sanitizadas ou valide via conector.

Todos os caminhos são relativos à raiz; links simbólicos/junctions não são seguidos.
Ao copiar/clonar contexto de outra raiz, o script recusa seu uso. Após confirmar
que é o projeto correto, `rebind --project <raiz>` atribui nova identidade e exige
revisão. Preferível versionar resumo/módulos/config/histórico e manter manifesto
local; em nova máquina, restaure o manifesto via processo revisado ou inicialize
em outra pasta e incorpore o conteúdo verificado. Não apague contexto para contornar
o bloqueio. Para v0.1, versionar também o manifesto e executar rebind é o fluxo
mais simples, desde que o caminho local possa ser publicado.

Saídas: 0 = comando concluído (resume pode conter alertas); 1 = erro; 2 = validate
encontrou pendências. Listas de fontes são limitadas a 40 entradas com total;
refine por módulo/fontes em projetos grandes. O roteamento sugere até 3 módulos,
sem carregá-los. `query` não faz busca full-text em toda a documentação.
