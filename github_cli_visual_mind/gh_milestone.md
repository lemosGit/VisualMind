---
id: gh:milestone
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Milestones

> A GitHub CLI não possui um subcomando `gh milestone` dedicado. A forma prática é usar `gh api` contra a API REST de milestones. A API oficial disponibiliza criação, listagem, consulta, atualização e eliminação de milestones. citeturn0search0

## gh:milestone:criar

```bash
gh api repos/OWNER/REPO/milestones \
  -f title="v1.0" \
  -f description="Primeira versão" \
  -f due_on="2026-12-31T23:59:59Z"
```

## gh:milestone:listar

```bash
gh api repos/OWNER/REPO/milestones
```

Apenas abertas:

```bash
gh api repos/OWNER/REPO/milestones -f state=open
```

## gh:milestone:visualizar

```bash
gh api repos/OWNER/REPO/milestones/1
```

## gh:milestone:editar

```bash
gh api --method PATCH repos/OWNER/REPO/milestones/1 \
  -f title="v1.1" \
  -f description="Nova versão"
```

## gh:milestone:fechar

```bash
gh api --method PATCH repos/OWNER/REPO/milestones/1 \
  -f state=closed
```

## gh:milestone:apagar

```bash
gh api --method DELETE repos/OWNER/REPO/milestones/1
```

## gh:milestone:usar

Uma Issue pode ser associada ao milestone na criação:

```bash
gh issue create \
  --title "Nova tarefa" \
  --milestone "v1.0"
```
