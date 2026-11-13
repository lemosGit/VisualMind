---
id: gh:workflow
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Workflows

## gh:workflow:listar

```bash
gh workflow list
```

## gh:workflow:visualizar

```bash
gh workflow view ci.yml
```

## gh:workflow:ativar

```bash
gh workflow enable ci.yml
```

## gh:workflow:desativar

```bash
gh workflow disable ci.yml
```

## gh:workflow:executar

```bash
gh workflow run ci.yml
```

Com branch:

```bash
gh workflow run ci.yml --ref develop
```

Com input:

```bash
gh workflow run deploy.yml -f environment=production
```
