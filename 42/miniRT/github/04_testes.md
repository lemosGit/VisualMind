# Plano de Testes

Testes organizados por milestone, para correr nos pontos de sincronização definidos em
`01_milestones.md`. Onde possível, guarda o `.rt` de teste em `scenes/` para reutilizar
durante a defesa.

## M1 — Fundamentos

| Teste | Como correr | Resultado esperado |
|---|---|---|
| `dot((1,0,0),(0,1,0))` | chamada direta em teste isolado | `0` |
| `cross((1,0,0),(0,1,0))` | idem | `(0,0,1)` |
| `normalize((3,4,0))` | idem | `(0.6,0.8,0)` |
| Parser lê `.rt` mínimo sem crash | `./miniRT scenes/minimo.rt` | Programa não crasha (ainda sem render) |

## M2 — Parsing robusto + Câmara

| Teste | Ficheiro `.rt` | Resultado esperado |
|---|---|---|
| Cena válida completa | `scenes/valido_completo.rt` | Carrega sem erro |
| `A` duplicado | `scenes/errors/ambient_duplicado.rt` | `"Error\n"` + saída limpa |
| Ratio ambient fora de `[0,1]` | `scenes/errors/ambient_ratio_invalido.rt` | `"Error\n"` |
| FOV fora de `[0,180]` | `scenes/errors/fov_invalido.rt` | `"Error\n"` |
| Ray do pixel central ≈ `forward` | teste isolado de `camera_get_ray_dir` | direção ≈ `(0,0,1)` no exemplo do módulo 3 |
| Ray do pixel esquerdo tem x negativo | idem | confirmado |

## M3 — Interseções primárias

| Teste | Setup | Resultado esperado |
|---|---|---|
| `hit_sphere` direto | raio `(0,0,-10)`→`(0,0,1)`, esfera centro `(0,0,0)` r=1 | `t=9`, normal `(0,0,-1)` |
| `hit_plane` direto | raio `(0,5,0)`→`(0,-1,0)`, plano `(0,0,0)` normal `(0,1,0)` | `t=5`, ponto `(0,0,0)` |
| Raio que não atinge nada | direção oposta ao objeto | retorna `0` (sem hit) |

## M4 — Cilindro + Janela

| Teste | Setup | Resultado esperado |
|---|---|---|
| `hit_cylinder` tampa | cilindro eixo `(0,0,1)` r=1 h=4, raio `(0,0,-10)`→`(0,0,1)` | atinge tampa base em `z=-2` |
| `hit_cylinder` corpo | mesmo cilindro, raio `(-10,0,0)`→`(1,0,0)` | atinge corpo em `x=-1` |
| Janela abre e pinta cor sólida | `make && ./miniRT scenes/qualquer.rt` | janela aparece pintada |
| ESC fecha limpo | pressionar ESC | processo termina, sem crash |
| Botão X fecha limpo | clicar no X | processo termina, sem crash |

## M5 — Integração I

| Teste | Setup | Resultado esperado |
|---|---|---|
| Cena de exemplo do subject | `scenes/exemplo_subject.rt` (PDF) | esfera, plano e cilindro visíveis (cor sólida) |
| Nenhum crash ao percorrer todos os pixels | idem | render completo sem segfault |

## M6 — Transformações + Iluminação

| Teste | Setup | Resultado esperado |
|---|---|---|
| `vec3_rotate` 90° | rodar `(1,0,0)` em torno de `(0,0,1)` | ≈ `(0,1,0)` |
| 8 cilindros rodados | cenas geradas no módulo 6 | todos renderizam sem crash |
| Sombra posicionada corretamente | esfera + plano + luz lateral | sombra no lado oposto à luz |
| Luz atrás do objeto | luz posicionada atrás da face visível | face só com ambient, sem preto total |
| Nenhum objeto 100% preto | qualquer cena | confirmado visualmente |

## M7 — Robustez

| Teste | Como correr | Resultado esperado |
|---|---|---|
| `valgrind` cena válida | `valgrind --leak-check=full ./miniRT scenes/valido.rt` | "no leaks are possible" |
| `valgrind` em cada `.rt` de erro | idem, um por um | mesmo resultado, sem leak mesmo em erro |
| `norminette` (ou equivalente) | correr sobre `srcs/` e `includes/` | zero erros |
| `make`, `make re`, `make clean`, `make fclean` | correr sequencialmente | sem erros, sem relink desnecessário na segunda `make` |
| 8 itens da checklist de robustez do parser | ver módulo 9 do guia técnico | todos verificados |

## M9 — Bónus

| Teste | Ficheiro | Resultado esperado |
|---|---|---|
| Specular visível | `scenes/bonus_specular.rt` | ponto de brilho nítido visível e móvel |
| Checkerboard | `scenes/bonus_checkerboard.rt` | padrão de tabuleiro nítido no plano |
| Multi-luz colorida | `scenes/bonus_multi_light.rt` | duas metades da esfera com tons diferentes |
| Cone | `scenes/bonus_cone.rt` | forma cónica reconhecível, sombreada e com sombra |
| Bump mapping | `scenes/bonus_bump.rt` | sombreamento irregular/orgânico visível |
| Combinação de bónus | `scenes/bonus_full.rt` | todos os bónus ativos funcionam em simultâneo, sem crash |
| `valgrind` + Norm no bónus | mesmo processo de M7, aplicado a `*_bonus.c/h` | limpo |

## Checklist final mandatory (antes de fechar M8)

- [ ] Esfera, plano, cilindro implementados, com interseções e "insides" corretos.
- [ ] Diâmetro da esfera e largura/altura do cilindro são configuráveis via `.rt`.
- [ ] Translação e rotação aplicadas corretamente a objetos, luzes e câmara (exceto
      esferas e luzes, que não rodam).
- [ ] Ambient e diffuse lighting implementados; hard shadows funcionam; nenhum objeto
      fica 100% escuro.
- [ ] ESC fecha a janela e termina o programa de forma limpa.
- [ ] Botão de fechar (X) da janela faz o mesmo.
- [ ] Programa aceita `.rt` como primeiro argumento.
- [ ] Elementos com identificador maiúsculo único (`A`, `C`) só podem aparecer uma vez.
- [ ] Qualquer erro de formato → `"Error\n"` + mensagem explicativa, saída limpa.
- [ ] Zero crashes (segfault, bus error, double free) em qualquer input testado.
- [ ] Zero memory leaks confirmados via valgrind/equivalente.
- [ ] Norm sem erros em todos os `.c`/`.h` do mandatory.
- [ ] Makefile com `$(NAME)`, `all`, `clean`, `fclean`, `re`, sem relink desnecessário.
- [ ] Conjunto de cenas de teste (`scenes/`) cobrindo cada elemento isoladamente e a
      cena combinada.
- [ ] README.md conforme `11_readme_submissao.md` do guia técnico.
