# Tarefas — Mandatory

Formato de cada tarefa: **Tarefa** (o que é) / **Objetivo** (porquê, o que resolve) /
**Entrega** (artefacto concreto e critério de "está pronto"). Numeração `A#`/`B#` indica
o responsável principal; tarefas marcadas **[PAR]** fazem-se em conjunto.

---

## Dev A — Motor (Matemática / Parsing / Geometria)

### A1 — Biblioteca de vetores
- **Tarefa**: Implementar `vec3.h`/`vec3.c` (add, sub, scale, dot, cross, length,
  normalize) conforme módulo 1 do guia técnico.
- **Objetivo**: Fornecer a base matemática usada por todo o resto do projeto (parser,
  câmara, interseções, luz).
- **Entrega**: `srcs/math/vec3.c` compilando sem warnings + resultados dos 3 casos de
  teste do módulo 1 (dot, cross, normalize) confirmados manualmente.

### A2 — Structs da cena e esqueleto do parser
- **Tarefa [PAR com B2]**: Definir em conjunto com Dev B as structs `t_scene`,
  `t_camera`, `t_light`, `t_sphere`, `t_plane`, `t_cylinder` no `includes/miniRT.h`.
- **Objetivo**: Contrato de dados comum antes de dividir o trabalho de parsing vs. render.
- **Entrega**: `includes/miniRT.h` com todas as structs, revisto e aprovado por ambos.

### A3 — Parsing de vetores, cores e números
- **Tarefa**: Implementar `parse_vec3`, `parse_color`, `is_valid_double` (módulo 2).
- **Objetivo**: Funções reutilizáveis de baixo nível para todos os parsers específicos
  (`A`, `C`, `L`, `sp`, `pl`, `cy`).
- **Entrega**: Funções testadas com strings válidas e inválidas (ver módulo 2, exercício 1).

### A4 — Parsing específico de objetos (`sp`, `pl`, `cy`)
- **Tarefa**: Implementar `parse_sphere`, `parse_plane`, `parse_cylinder`, adicionando
  cada objeto a uma lista ligada em `t_scene`.
- **Objetivo**: Popular a cena com os objetos geométricos a renderizar.
- **Entrega**: `.rt` com 1 esfera + 1 plano + 1 cilindro carrega corretamente
  (confirmar valores via `printf` de debug).

### A5 — Interseção esfera e plano
- **Tarefa**: Implementar `hit_sphere`, `hit_plane` (módulo 4).
- **Objetivo**: Determinar se/onde um raio atinge estes dois objetos.
- **Entrega**: Os 3 casos de teste do módulo 4 (interseção esfera, interseção plano,
  "não atinge nada") a passar.

### A6 — Interseção cilindro
- **Tarefa**: Implementar `hit_cylinder_body`, `hit_cylinder_cap`, `hit_cylinder`
  (módulo 5).
- **Objetivo**: Cobrir o objeto geometricamente mais complexo do mandatory.
- **Entrega**: Os 2 casos de teste do módulo 5 (corpo vs. tampa) a passar.

### A7 — `scene_intersect` (função de fronteira com Dev B)
- **Tarefa**: Implementar a função que percorre todos os objetos da cena e devolve o
  hit mais próximo (usa A5 e A6 internamente).
- **Objetivo**: Ponto único de entrada que Dev B vai chamar no loop de render e no
  cálculo de sombras.
- **Entrega**: `int scene_intersect(t_scene *scene, t_ray ray, t_hit *hit)` testado com
  uma cena de 3 objetos, confirmando que devolve sempre o mais próximo da câmara.

### A8 — Transformações (rotação)
- **Tarefa**: Implementar `vec3_rotate` (Rodrigues, módulo 6) e gerar cenas de teste
  com objetos rodados.
- **Objetivo**: Suportar rotação de objetos/câmara conforme exigido pelo subject.
- **Entrega**: Teste do módulo 6 (rodar `(1,0,0)` 90° em torno de `(0,0,1)`) a passar;
  8 cenas de cilindro rodado geradas e renderizáveis sem crash.

### A9 — Auditoria de memória do lado do motor
- **Tarefa**: Escrever `free_scene`, `free_objects`, `free_lights` e confirmar zero
  leaks nas listas ligadas geridas por A2–A6.
- **Objetivo**: Cumprir o requisito de zero memory leaks (módulo 9).
- **Entrega**: `valgrind`/equivalente limpo ao carregar e destruir várias cenas seguidas.

---

## Dev B — Render (Câmara / Iluminação / Janela / Robustez)

### B1 — Makefile e estrutura de pastas
- **Tarefa**: Criar o `Makefile` (regras `$(NAME)`, `all`, `clean`, `fclean`, `re`,
  `bonus`), estrutura de pastas conforme `00_GUIA_GERAL.md`, integração da `libft`.
- **Objetivo**: Ambiente de build funcional desde o commit inicial.
- **Entrega**: `make`, `make re`, `make clean`, `make fclean` a funcionar sem erros
  antes de existir qualquer lógica de negócio.

### B2 — Structs da cena e esqueleto do parser
- **Tarefa [PAR com A2]**: Ver A2 — feito em conjunto.
- **Entrega**: mesma de A2.

### B3 — Validação de regras de negócio do parser
- **Tarefa**: Implementar `parse_ambient`, `parse_camera`, `parse_light`, incluindo
  validação de unicidade de `A`/`C`, intervalos de FOV/ratio, contagem de tokens
  (módulo 2).
- **Objetivo**: Garantir que ficheiros `.rt` malformados são rejeitados corretamente.
- **Entrega**: Os 3 ficheiros de teste do módulo 2 (válido / `A` duplicado / ratio fora
  de intervalo) com o comportamento esperado.

### B4 — Câmara e geração de raios
- **Tarefa**: Implementar `camera_build_basis`, `camera_get_ray_dir` (módulo 3).
- **Objetivo**: Traduzir cada pixel da imagem num raio no espaço 3D da cena.
- **Entrega**: Os 3 testes do módulo 3 (pixel central, esquerda, topo) com sinais/
  direções corretos.

### B5 — Janela MLX mínima
- **Tarefa**: `mlx_init`, `mlx_new_window`, `mlx_new_image`, hooks de ESC e botão de
  fechar, a pintar uma cor sólida (módulo 8, exercício 1).
- **Objetivo**: Confirmar que o ambiente gráfico funciona antes de ligar o raytracing.
- **Entrega**: Janela abre, pinta cor sólida, fecha limpo por ESC e por X, sem leak.

### B6 — Loop de render completo
- **Tarefa**: `render_scene` a chamar `camera_get_ray_dir` (B4) + `scene_intersect`
  (A7) para cada pixel, e escrever no buffer de imagem.
- **Objetivo**: Primeira imagem real renderizada da cena de exemplo do subject.
- **Entrega**: Cena de exemplo do PDF do subject visível na janela (sem shading ainda,
  cor sólida por objeto está OK nesta fase).

### B7 — Iluminação
- **Tarefa**: Implementar `compute_lighting` (ambient + diffuse) e `in_shadow`
  (módulo 7).
- **Objetivo**: Cumprir o requisito de ambient/diffuse lighting e hard shadows.
- **Entrega**: Os 2 testes do módulo 7 (sombra visível corretamente posicionada; luz
  atrás do objeto só com ambient) a passar visualmente.

### B8 — Gestão de erros central
- **Tarefa**: Implementar `error_exit` e integrar em todos os pontos de falha do
  parser e da inicialização MLX (módulo 9).
- **Objetivo**: Nenhum erro pode causar crash — sempre saída limpa com `"Error\n"`.
- **Entrega**: Checklist de robustez do módulo 9 (8 itens) todos verificados com `.rt`
  de teste dedicados em `scenes/errors/`.

### B9 — Auditoria de memória do lado do render
- **Tarefa**: Confirmar que `mlx_destroy_image`/`mlx_destroy_window` são sempre
  chamados no caminho de fecho (ESC, botão X, e erro fatal).
- **Objetivo**: Zero leaks também no lado gráfico.
- **Entrega**: `valgrind`/equivalente limpo ao abrir e fechar a janela várias vezes,
  incluindo via erro forçado.

---

## [PAR] Tarefas finais do mandatory

### P1 — Integração e revisão cruzada
- **Tarefa**: Cada um revê o código do outro (PR review linha a linha).
- **Objetivo**: Apanhar bugs de interface antes da entrega, e garantir que ambos
  percebem o projeto inteiro (importante para a defesa, que é feita a dois).
- **Entrega**: Todos os PRs de M0–M7 aprovados por ambos, comentários resolvidos.

### P2 — Checklist final do subject
- **Tarefa**: Percorrer o subject linha a linha e confirmar cada requisito.
- **Objetivo**: Não perder pontos por esquecimento de um detalhe do enunciado.
- **Entrega**: Ver checklist completa em `04_testes.md`, secção "Checklist final
  mandatory", toda marcada.
