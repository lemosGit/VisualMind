---
id: gh:pr
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Pull Requests

## gh:pr:criar

```bash
gh pr create
```

Com título e descrição:

```bash
gh pr create \
  --title "Implementar login" \
  --body "Implementa o fluxo de autenticação."
```

Usando informações dos commits:

```bash
gh pr create --fill
```

Definir branches:

```bash
gh pr create --base develop --head feature/login
```

Adicionar reviewer, milestone e project:

```bash
gh pr create \
  --reviewer username \
  --milestone "v1.0" \
  --project "Roadmap"
```

## gh:pr:listar

```bash
gh pr list
```

## gh:pr:visualizar

```bash
gh pr view 123
```

## gh:pr:checkout

```bash
gh pr checkout 123
```

## gh:pr:editar

```bash
gh pr edit 123 --title "Novo título"
```

## gh:pr:comentar

```bash
gh pr comment 123 --body "Revisto."
```

## gh:pr:fechar

```bash
gh pr close 123
```

## gh:pr:reabrir

```bash
gh pr reopen 123
```

## gh:pr:merge

```bash
gh pr merge 123
```

Squash:

```bash
gh pr merge 123 --squash
```

## gh:pr:revisar

Aprovar:

```bash
gh pr review 123 --approve
```

Solicitar alterações:

```bash
gh pr review 123 --request-changes \
  --body "Corrigir os testes."
```

## gh:pr:checks

```bash
gh pr checks 123
```
