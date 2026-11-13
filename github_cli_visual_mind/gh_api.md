---
id: gh:api
tipo: referencia
dominio: github_cli
---
# GitHub CLI — API

## Conceito

`gh api` permite chamar diretamente a API do GitHub. É especialmente útil quando não existe um subcomando específico para a operação.

## gh:api:get

```bash
gh api repos/OWNER/REPO
```

## gh:api:post

```bash
gh api repos/OWNER/REPO/issues \
  -f title="Nova Issue" \
  -f body="Descrição"
```

## gh:api:patch

```bash
gh api --method PATCH repos/OWNER/REPO/issues/123 \
  -f title="Título atualizado"
```

## gh:api:delete

```bash
gh api --method DELETE repos/OWNER/REPO/issues/123
```

## gh:api:json

```bash
gh api repos/OWNER/REPO --jq '.full_name'
```

## Regra

Prefere:

```text
gh <dominio> <acao>
```

quando a CLI oferecer o comando.

Usa:

```text
gh api ...
```

quando precisares de uma operação não exposta por um subcomando dedicado.
