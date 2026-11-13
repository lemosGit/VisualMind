# Guia miniRT — Roteiro Incremental e Modular

> Objetivo deste guia: levar-te do zero até um ray tracer funcional (mandatory) e depois
> até os bónus, em passos pequenos, testáveis, cada um com teoria mínima + exemplo +
> exercício prático. Nada de escrever o projeto inteiro de uma vez — cada módulo produz
> algo que compila e que dá para testar isoladamente antes de avançar.

## Como usar este guia

1. Segue os módulos pela ordem. Cada um assume que o anterior está a funcionar.
2. Em cada módulo há três partes:
   - **Conceito** — o mínimo de teoria necessária para avançar.
   - **Exemplo** — código pequeno, isolado, compilável.
   - **Exercício** — algo para fazeres tu, com critério de "está correto quando...".
3. Faz commit no fim de cada módulo (Conventional Commits: `feat(vec): add dot product`,
   `feat(parser): parse camera line`, etc.). Isto dá-te checkpoints para voltar atrás.
4. Só avanças para o bónus depois do mandatory estar **perfeito** (sem crashes, sem leaks,
   Norm ok) — é literalmente um requisito da correção.

## Roteiro (ordem recomendada)

| # | Módulo | Entrega no fim do módulo |
|---|--------|---------------------------|
| 1 | `01_matematica_vetores.md` | Biblioteca `vec3` testada (dot, cross, norm, add, sub, scale) |
| 2 | `02_parsing_scene.md` | Parser do `.rt` que valida e preenche uma `t_scene` |
| 3 | `03_camera_rays.md` | Geração de raios por pixel a partir da câmara |
| 4 | `04_intersecoes_esfera_plano.md` | `hit_sphere`, `hit_plane` com testes unitários |
| 5 | `05_intersecoes_cilindro.md` | `hit_cylinder` (corpo + tampas) |
| 6 | `06_transformacoes.md` | Translação/rotação de objetos, luzes e câmara |
| 7 | `07_iluminacao.md` | Ambient + diffuse + sombras duras |
| 8 | `08_minilibx_janela.md` | Janela MLX a desenhar o frame buffer, ESC/close funcionam |
| 9 | `09_erros_e_norm.md` | Gestão de erros, Makefile, Norm, memória |
| 10 | `10_bonus.md` | Specular (Phong), checkerboard, multi-luzes coloridas, 2º objeto, bump mapping |
| 11 | `11_readme_submissao.md` | README.md conforme exigido + cenas de teste |

## Estrutura de pastas sugerida

```
miniRT/
├── Makefile
├── README.md
├── includes/
│   └── miniRT.h
├── srcs/
│   ├── main.c
│   ├── parser/
│   │   ├── parse_scene.c
│   │   ├── parse_camera.c
│   │   ├── parse_light.c
│   │   └── parse_objects.c
│   ├── math/
│   │   ├── vec3.c
│   │   └── matrix.c
│   ├── render/
│   │   ├── ray.c
│   │   ├── camera.c
│   │   └── intersections.c
│   ├── lighting/
│   │   └── lighting.c
│   ├── window/
│   │   └── mlx_hooks.c
│   └── utils/
│       └── error.c
├── libft/
└── scenes/
    ├── 01_sphere_only.rt
    ├── 02_plane_only.rt
    ├── 03_cylinder_only.rt
    └── 04_full_scene.rt
```

Isto casa bem com o teu hábito de manter frontend/backend (ou aqui, parser/render/window)
separados por responsabilidade — mesma lógica de "camadas" que já usas noutros projetos.

## Regra de ouro para todo o projeto

Escreve sempre a versão mais simples possível que compila e corre, testa-a com uma cena
mínima, só depois acrescentas complexidade. Ray tracing tem muitos sítios onde um sinal
trocado ou uma normalização esquecida te dá horas de debugging visual — testar cedo e
pouco de cada vez poupa-te esse sofrimento.

Segue para `01_matematica_vetores.md`.
