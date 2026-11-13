---
id: gh:project
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Projects

## Preparação

Verifica a autenticação:

```bash
gh auth status
```

Se necessário:

```bash
gh auth refresh -s project
```

## gh:project:criar

```bash
gh project create --owner @me --title "Roadmap"
```

## gh:project:listar

```bash
gh project list
```

## gh:project:visualizar

```bash
gh project view 1 --owner @me
```

Abrir no navegador:

```bash
gh project view 1 --owner @me --web
```

## gh:project:editar

```bash
gh project edit 1 --owner @me --title "Roadmap 2026"
```

## gh:project:fechar

```bash
gh project close 1 --owner @me
```

## gh:project:apagar

```bash
gh project delete 1 --owner @me
```

## gh:project:item:listar

```bash
gh project item-list 1 --owner @me
```

## gh:project:item:adicionar

```bash
gh project item-add 1 --owner @me \
  --url https://github.com/OWNER/REPO/issues/123
```

## gh:project:item:criar

```bash
gh project item-create 1 --owner @me \
  --title "Implementar autenticação"
```

## gh:project:item:arquivar

```bash
gh project item-archive 1 --owner @me --id ITEM_ID
```

## gh:project:item:apagar

```bash
gh project item-delete 1 --owner @me --id ITEM_ID
```

## gh:project:field:listar

```bash
gh project field-list 1 --owner @me
```
