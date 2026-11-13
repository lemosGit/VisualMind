---
id: gh:label
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Labels

## gh:label:listar

```bash
gh label list
```

## gh:label:criar

```bash
gh label create bug
```

Com descrição:

```bash
gh label create bug --description "Problema encontrado."
```

Com cor:

```bash
gh label create bug --color FF0000
```

## gh:label:editar

```bash
gh label edit bug --description "Descrição atualizada."
```

## gh:label:apagar

```bash
gh label delete bug
```

## gh:label:usar

```bash
gh issue create \
  --title "Erro no login" \
  --label bug
```
