---
id: gh:issue
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Issues

## gh:issue:criar

```bash
gh issue create
```

Com parâmetros:

```bash
gh issue create \
  --title "Corrigir login" \
  --body "Descrever o problema."
```

Com label, milestone e project:

```bash
gh issue create \
  --title "Corrigir login" \
  --label bug \
  --milestone "v1.0" \
  --project "Roadmap"
```

## gh:issue:listar

```bash
gh issue list
```

## gh:issue:visualizar

```bash
gh issue view 123
```

Abrir no navegador:

```bash
gh issue view 123 --web
```

## gh:issue:editar

```bash
gh issue edit 123 --title "Novo título"
```

## gh:issue:comentar

```bash
gh issue comment 123 --body "Atualização concluída."
```

## gh:issue:fechar

```bash
gh issue close 123
```

## gh:issue:reabrir

```bash
gh issue reopen 123
```

## gh:issue:apagar

```bash
gh issue delete 123
```

## gh:issue:desenvolver

```bash
gh issue develop 123 --name feature/login --checkout
```
