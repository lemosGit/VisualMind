---
id: gh:release
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Releases

## gh:release:criar

```bash
gh release create v1.0.0
```

Com notas:

```bash
gh release create v1.0.0 \
  --title "v1.0.0" \
  --notes "Primeira versão."
```

Notas automáticas:

```bash
gh release create v1.0.0 --generate-notes
```

Draft:

```bash
gh release create v1.0.0 --draft
```

Pre-release:

```bash
gh release create v1.0.0 --prerelease
```

Com asset:

```bash
gh release create v1.0.0 ./dist/app.tar.gz
```

## gh:release:listar

```bash
gh release list
```

## gh:release:visualizar

```bash
gh release view v1.0.0
```

## gh:release:editar

```bash
gh release edit v1.0.0 --title "v1.0.0 final"
```

## gh:release:apagar

```bash
gh release delete v1.0.0
```

## gh:release:download

```bash
gh release download v1.0.0
```

## gh:release:upload

```bash
gh release upload v1.0.0 ./dist/app.tar.gz
```
