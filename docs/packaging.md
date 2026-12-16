# Empacotamento e distribuição

## Fluxo

`skills/` (fonte) → `skills/catalog.json` (registro) → `tools/build_packages.mjs` → `packages/<finalidade>/<nome>-v<versão>.zip` → GitHub Releases.

- `node tools/build_packages.mjs` gera pacotes, `packages/SHA256SUMS.txt` e o catálogo no `README.md` e no `CATALOG.md`.
- `--check` falha se algo estiver desatualizado; `--lint` só valida. Testes: `node --test tools/build_packages.test.mjs`.
- O ZIP contém a pasta `<nome>/` com `SKILL.md`, sem compressão e com data fixa (mesmo conteúdo, mesmo hash).

## Regras que bloqueiam a publicação

Skill não registrada; `name` diferente; falta de `LICENSE` em conteúdo de terceiros; tipo de arquivo fora da lista; padrão de segredo; conteúdo alterado sem nova versão. A varredura é por padrões e **não substitui revisão humana**, sobretudo para dados corporativos.

`"distribute": false` mantém a skill fora de `packages/`. Atenção: tudo em `skills/` já é público neste repositório; o campo não protege conteúdo restrito.

## GitHub Actions (`.github/workflows/packages.yml`)

| Job | Quando | Permissão | Faz |
| --- | --- | --- | --- |
| `validar` | Pull Request, push na `main`, manual | leitura | validador, testes e lint |
| `publicar` | push na `main` ou manual | `contents: write` | gera pacotes, grava o que mudou e cria Releases |

Não há loop: o commit automático usa `GITHUB_TOKEN` (não dispara workflows) e leva `[skip ci]`. Não usa segredos adicionais. Execução manual: aba **Actions** → **Pacotes de skills** → **Run workflow**.

## Versões anteriores

`packages/` guarda só a versão atual; cada versão vira uma Release `<nome>-v<versão>` com o ZIP e o hash, que não é sobrescrita.

## Retirar uma publicação

Marque `"distribute": false`, rode o build e apague a Release correspondente. O histórico do Git continua público: conteúdo publicado por engano deve ser tratado como exposto.
