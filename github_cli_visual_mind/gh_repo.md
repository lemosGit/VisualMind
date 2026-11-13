---
id: gh:repo
tipo: referencia
dominio: github_cli
---
# GitHub CLI — Repository

## gh:repo:criar

```bash
gh repo create nome-do-repo --public
gh repo create nome-do-repo --private
```

Criar a partir do diretório atual e fazer push:

```bash
gh repo create nome-do-repo --private --source=. --push
```

Criar e clonar:

```bash
gh repo create nome-do-repo --public --clone
```

## gh:repo:clonar

```bash
gh repo clone OWNER/REPO
```

## gh:repo:listar

```bash
gh repo list
```

## gh:repo:visualizar

```bash
gh repo view
```

Abrir no navegador:

```bash
gh repo view --web
```

## gh:repo:editar

```bash
gh repo edit --description "Nova descrição"
```

## gh:repo:renomear

```bash
gh repo rename novo-nome
```

## gh:repo:arquivar

```bash
gh repo archive
```

## gh:repo:eliminar

```bash
gh repo delete OWNER/REPO
```

> Operação destrutiva. Confirma o repositório antes de executar.

## gh:repo:definir-default

```bash
gh repo set-default OWNER/REPO
```
