# miniRT — Distribuição de Tarefas em Equipa (2 elementos)

> Complementa o guia técnico modular (`00_GUIA_GERAL.md` e módulos `01`–`11`). Este
> documento organiza **quem faz o quê, por quando, e como validar**, do primeiro commit
> até ao bónus.

## Papéis

Para minimizar bloqueios mútuos, dividimos por **camada de responsabilidade**, não por
"quem sabe mais de quê" — assim cada um domina uma fatia vertical do projeto e a
integração acontece em pontos de sincronização bem definidos (fim de cada milestone).

- **Dev A — "Motor" (Core/Matemática/Geometria)**
  Vetores, parsing do `.rt`, interseções (esfera, plano, cilindro), transformações.
  É quem garante que "o que existe na cena" está matematicamente correto.

- **Dev B — "Render" (Sistema/Visualização)**
  Câmara e geração de raios, iluminação, janela MLX e loop de render, gestão de erros
  e Makefile. É quem garante que "o que existe na cena" chega corretamente ao ecrã.

Esta divisão está desenhada para que, a maior parte do tempo, cada um trabalhe em
ficheiros diferentes (menos conflitos de merge) e só se cruzem nos pontos de
integração explícitos abaixo.

## Contrato de interface (definir ANTES de dividir o trabalho)

Antes de qualquer código, sentem-se os dois 30–60 min e definem em conjunto, num
ficheiro `includes/miniRT.h` inicial (commit conjunto, `git commit --author` ou par
programming):

- Struct `t_vec3`.
- Struct `t_ray` (`origin`, `dir`).
- Struct `t_hit` (`t`, `point`, `normal`, `color`, e se quiserem já `object_id`/ponteiro
  para material, a pensar no bónus de specular/checkerboard).
- Structs `t_scene`, `t_camera`, `t_light`, `t_sphere`, `t_plane`, `t_cylinder`.
- Assinaturas das funções de fronteira entre os dois: `hit_sphere`, `hit_plane`,
  `hit_cylinder`, `scene_intersect` (Dev A fornece; Dev B consome),
  `camera_get_ray_dir`, `compute_lighting` (Dev B fornece; usado no loop de render).

Isto é o equivalente ao "definir o schema/API antes de separar frontend e backend" —
mesma lógica que já aplicas noutros projetos, só que aqui em C com structs em vez de
JSON.

## Ficheiro de referência

Ver `01_milestones.md` para o calendário de sincronizações, `02_tarefas_mandatory.md`
e `03_tarefas_bonus.md` para a lista detalhada de tarefas (Tarefa / Objetivo / Entrega),
`04_testes.md` para o plano de testes por milestone, e `05_workflow_git_github.md` para
branches, commits, PRs e o board do GitHub.
