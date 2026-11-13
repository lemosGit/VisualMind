# Módulo 1 — Matemática de Vetores

## Conceito

Todo o miniRT assenta em vetores 3D (`x, y, z`). As operações que vais usar constantemente:

- **Adição/Subtração**: mover pontos, calcular direções entre dois pontos.
- **Escala (multiplicar por escalar)**: encurtar/alongar um vetor.
- **Norma (comprimento)** e **normalização**: transformar um vetor em direção unitária
  (comprimento 1) — essencial porque o subject exige vetores normalizados (eixo do
  cilindro, normal do plano, direção da câmara).
- **Produto escalar (dot product)**: mede o ângulo entre dois vetores. Usado em:
  - Luz difusa (Lambert): `intensidade = max(0, dot(normal, direcao_luz))`
  - Testar se um ponto está "à frente" da câmara.
  - Resolver a equação quadrática da esfera/cilindro.
- **Produto vetorial (cross product)**: dá um vetor perpendicular a dois outros. Usado
  para construir a base local da câmara (right, up, forward) e para geometria do cilindro.

Fórmulas:

```
dot(a, b)   = a.x*b.x + a.y*b.y + a.z*b.z
cross(a, b) = (a.y*b.z - a.z*b.y,
               a.z*b.x - a.x*b.z,
               a.x*b.y - a.y*b.x)
norma(a)    = sqrt(dot(a, a))
normalizar(a) = a / norma(a)   (cuidado com norma == 0)
```

## Exemplo

```c
// vec3.h
typedef struct s_vec3
{
    double x;
    double y;
    double z;
}   t_vec3;

t_vec3  vec3_add(t_vec3 a, t_vec3 b);
t_vec3  vec3_sub(t_vec3 a, t_vec3 b);
t_vec3  vec3_scale(t_vec3 a, double t);
double  vec3_dot(t_vec3 a, t_vec3 b);
t_vec3  vec3_cross(t_vec3 a, t_vec3 b);
double  vec3_length(t_vec3 a);
t_vec3  vec3_normalize(t_vec3 a);
```

```c
// vec3.c
#include "vec3.h"
#include <math.h>

t_vec3  vec3_add(t_vec3 a, t_vec3 b)
{
    return ((t_vec3){a.x + b.x, a.y + b.y, a.z + b.z});
}

t_vec3  vec3_sub(t_vec3 a, t_vec3 b)
{
    return ((t_vec3){a.x - b.x, a.y - b.y, a.z - b.z});
}

t_vec3  vec3_scale(t_vec3 a, double t)
{
    return ((t_vec3){a.x * t, a.y * t, a.z * t});
}

double  vec3_dot(t_vec3 a, t_vec3 b)
{
    return (a.x * b.x + a.y * b.y + a.z * b.z);
}

t_vec3  vec3_cross(t_vec3 a, t_vec3 b)
{
    return ((t_vec3){
        a.y * b.z - a.z * b.y,
        a.z * b.x - a.x * b.z,
        a.x * b.y - a.y * b.x});
}

double  vec3_length(t_vec3 a)
{
    return (sqrt(vec3_dot(a, a)));
}

t_vec3  vec3_normalize(t_vec3 a)
{
    double len;

    len = vec3_length(a);
    if (len == 0.0)
        return (a);
    return (vec3_scale(a, 1.0 / len));
}
```

## Exercício

1. Implementa `vec3.c`/`vec3.h` como acima (podes acrescentar `vec3_neg`, útil mais tarde).
2. Escreve um pequeno `main` de teste (não faz parte da entrega final, só teu) que:
   - Calcule `dot((1,0,0), (0,1,0))` → deve dar `0` (perpendiculares).
   - Calcule `cross((1,0,0), (0,1,0))` → deve dar `(0,0,1)`.
   - Normalize `(3,4,0)` → deve dar `(0.6, 0.8, 0)`.
3. **Critério de sucesso**: os três resultados batem certo à mão antes de continuares.
   Se `cross` te der o vetor errado, confere a ordem dos termos — é o erro mais comum aqui.

Quando isto estiver testado e a compilar sem warnings (`-Wall -Wextra -Werror`), segue
para `02_parsing_scene.md`.
