---
id: gh:alias
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Aliases

## gh:alias:criar

```bash
gh alias set issues 'issue list'
```

Depois:

```bash
gh issues
```

Outro exemplo:

```bash
gh alias set prs 'pr list'

# 1. Criar alias para Issues concluídas
gh alias set issues-done 'issue list --state closed'

# 2. Issues abertas
gh alias set issues-open 'issue list --state open'

# Issues com label
gh alias set issues-done 'issue list --label done'

# 4. Issues em progresso
gh alias set issues-progress 'issue list --label in-progress'

# 5. Issues para fazer
gh alias set issues-todo 'issue list --label todo'
```

## gh:alias:listar

```bash
gh alias list
```

## gh:alias:apagar

```bash
gh alias delete issues
```


