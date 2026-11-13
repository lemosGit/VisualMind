# Workflow Git & GitHub

## Estratégia de branches (Git Flow simplificado)

```
main        → só recebe merges de develop nos pontos de milestone fechada (M5, M8, M10)
develop     → branch de integração contínua, sempre num estado que compila
feature/*   → uma branch por tarefa (A1, B4, etc.)
```

Convenção de nomes de branch: `feature/<id-tarefa>-<descricao-curta>`, por exemplo:
- `feature/a1-vec3-lib`
- `feature/b6-render-loop`
- `feature/a10-bonus-specular`

## Fluxo por tarefa

1. Criar a branch a partir de `develop` atualizado:
   ```
   git checkout develop
   git pull
   git checkout -b feature/a5-hit-sphere-plane
   ```
2. Trabalhar em commits pequenos e frequentes (ver convenção abaixo).
3. Abrir Pull Request para `develop` assim que a tarefa estiver testada localmente
   (ver `04_testes.md` para os testes da milestone correspondente).
4. **O outro elemento da equipa revê o PR** antes do merge — mesmo em tarefas
   individuais, isto é o que garante que ambos entendem o projeto inteiro (essencial
   para a defesa, que é feita a dois).
5. Merge para `develop` só depois de aprovação + testes a passar.
6. Apagar a branch `feature/*` depois do merge.

## Conventional Commits

Usar sempre o formato `tipo(escopo): descrição curta`, escopo alinhado com a
estrutura de pastas do guia técnico:

```
feat(math): add vec3 dot and cross product
feat(parser): parse ambient and camera lines
fix(cylinder): correct cap normal direction
test(sphere): add intersection edge case for tangent ray
refactor(lighting): extract shadow ray offset into constant
docs(readme): add AI usage section
chore(makefile): add bonus rule
```

Tipos recomendados: `feat`, `fix`, `refactor`, `test`, `docs`, `chore`, `perf`.

## Issues e Project Board

Criar um GitHub Project (board Kanban) com colunas:

```
Backlog → A Fazer → Em Progresso → Em Revisão (PR aberto) → Concluído
```

Cada tarefa de `02_tarefas_mandatory.md` e `03_tarefas_bonus.md` vira uma **Issue**,
com:
- Título: `[A5] Interseção esfera e plano`
- Corpo: copiar Tarefa / Objetivo / Entrega do documento correspondente.
- Label por responsável: `dev-a` / `dev-b` / `par`.
- Label por milestone: `M1`, `M2`, ... (usar também as **Milestones** nativas do
  GitHub, uma por cada linha de `01_milestones.md`).
- Vincular ao PR que a resolve (`Closes #<numero-da-issue>` na descrição do PR).

Isto dá-te, no fim, um histórico rastreável de "que tarefa resolveu que problema em
que commit" — útil tanto para organização como para a parte da defesa em que
justificam decisões técnicas.

## Proteções recomendadas no repositório

- Branch `main` e `develop` protegidas: não aceitar push direto, só via PR.
- Exigir pelo menos 1 aprovação (o outro elemento) antes de merge.
- Ativar checks obrigatórios se configurarem CI (ver secção opcional abaixo).

## CI opcional (GitHub Actions)

Não é exigido pelo subject, mas evita "esqueci-me de correr `make re` antes de
enviar". Um workflow mínimo:

```yaml
# .github/workflows/build.yml
name: build
on: [pull_request, push]
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install MLX dependencies
        run: sudo apt-get update && sudo apt-get install -y libxext-dev libbsd-dev
      - name: Build mandatory
        run: make
      - name: Build bonus
        run: make bonus
```

(Ajustar dependências ao SO/imagem da MLX que usam — Linux X11 vs. minilibx-linux têm
pacotes ligeiramente diferentes; confirmar no README da vossa versão da MLX.)

## Rotina sugerida de sincronização

- **Diária curta (15 min)**: o que cada um fez ontem, o que vai fazer hoje, algum
  bloqueio na interface (`t_hit`, `t_scene`, etc.).
- **No fim de cada milestone**: sessão conjunta para correr `04_testes.md` da
  milestone e decidir se avançam ou ficam a corrigir.
- **Antes de M8 (fecho do mandatory) e antes de M10 (submissão)**: revisão cruzada
  completa do código um do outro, como se fossem os avaliadores da correção por pares.
