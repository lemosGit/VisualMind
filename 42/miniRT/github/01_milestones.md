# Milestones

Cada milestone termina com um **ponto de sincronização** (os dois revêm juntos, correm
os testes de `04_testes.md`, fazem merge para `develop`). Não avancem para a milestone
seguinte com a anterior a falhar testes — é exatamente a mesma regra do guia técnico
("não avances com o módulo anterior instável").

| Milestone | Conteúdo | Dev A entrega | Dev B entrega | Sincronização |
|---|---|---|---|---|
| **M0 — Setup** | Repo, estrutura de pastas, Makefile esqueleto, libft, header comum | Revisão do header comum | Makefile + estrutura de pastas | Header `miniRT.h` aprovado por ambos |
| **M1 — Fundamentos** | Matemática + Parser | `vec3.c` testado (módulo 1) | Esqueleto do parser + structs preenchidas a partir do `.rt` (módulo 2, sem validação fina ainda) | `vec3` compila e passa testes; parser lê um `.rt` simples sem crashar |
| **M2 — Parsing robusto + Câmara** | Validação completa do parser; câmara e raios | Apoio na validação de vetores/cores do parser | Parser validado (módulo 2 completo) + `camera_get_ray_dir` (módulo 3) | `.rt` de teste (válidos e inválidos) todos com resultado esperado |
| **M3 — Interseções primárias** | Esfera e Plano | `hit_sphere`, `hit_plane` testados (módulo 4) | Início do módulo 8 (janela MLX mínima, sem render real ainda) | Testes numéricos do módulo 4 batem certo |
| **M4 — Cilindro + Janela** | Cilindro; janela funcional | `hit_cylinder` completo (módulo 5) | Janela MLX a desenhar frame buffer sólido, ESC/X a funcionar (módulo 8) | Cilindro testado isoladamente; janela abre/fecha limpo |
| **M5 — Integração I** | Primeira imagem renderizada | Junta-se a Dev B para ligar `scene_intersect` ao loop de render | `render_scene` a chamar `scene_intersect` + `camera_get_ray_dir` | Cena de exemplo do subject aparece no ecrã (sem luz ainda: cor sólida por objeto) |
| **M6 — Transformações + Iluminação** | Rotação/translação; ambient/diffuse/sombras | `vec3_rotate` + testes (módulo 6) | `compute_lighting` + `in_shadow` (módulo 7) | Imagem com sombreamento e sombras visíveis |
| **M7 — Robustez** | Erros, memória, Norm | Audita leaks no parser/geometria | Audita leaks no render/MLX; `error_exit` central (módulo 9) | `valgrind` limpo; Norm sem erros; Makefile completo |
| **M8 — Mandatory completo** | Revisão cruzada geral | Revê código de Dev B | Revê código de Dev A | Checklist do subject 100% cumprida (ver `04_testes.md`) — **ponto de não retorno para bónus** |
| **M9 — Bónus** | Ver `03_tarefas_bonus.md` | Specular + Cone (10.3, 10.4) | Checkerboard + Multi-luzes + Bump mapping (10.1, 10.2, 10.5) | Cada bónus com cena de teste própria funcionando |
| **M10 — Submissão** | README, cenas finais, defesa | Prepara explicação técnica de geometria/matemática | Prepara explicação técnica de render/MLX/erros | README completo; repo limpo; ensaio da defesa a dois |

## Regra de avanço

Uma milestone só é dada como fechada quando:
1. O código correspondente está mergeado em `develop` (ver `05_workflow_git_github.md`).
2. Os testes listados em `04_testes.md` para essa milestone passam.
3. Não há warnings de compilação nem leaks introduzidos.

Se um dos dois terminar a sua parte antes do outro, a melhor forma de aproveitar o
tempo **não** é adiantar-se sozinho na milestone seguinte (arrisca retrabalho se o
contrato de interface mudar), mas sim:
- Escrever/enriquecer as cenas de teste (`scenes/`) para a milestone atual e seguinte.
- Rever o código já escrito pelo colega (PR review antecipado).
- Adiantar documentação (comentários, README parcial).
