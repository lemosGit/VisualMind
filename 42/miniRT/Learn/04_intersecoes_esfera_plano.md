# Módulo 4 — Interseções: Esfera e Plano

## Conceito

Um raio é `P(t) = origem + t * direcao`, com `t >= 0`. "Intersetar" um objeto é resolver
para que valores de `t` o raio toca a superfície, e ficar com o **menor `t` positivo**
(o ponto mais próximo da câmara).

### Esfera

Esfera de centro `C` e raio `r`. Substituindo `P(t)` na equação da esfera
`|P(t) - C|^2 = r^2` obténs uma quadrática em `t`:

```
oc = origem - centro
a = dot(dir, dir)          // = 1 se dir normalizado
b = 2 * dot(oc, dir)
c = dot(oc, oc) - r*r
discriminante = b*b - 4*a*c

se discriminante < 0: sem interseção
t1 = (-b - sqrt(discriminante)) / (2*a)
t2 = (-b + sqrt(discriminante)) / (2*a)
```

Escolhe o menor `t` positivo entre `t1` e `t2`. Isto já trata o "dentro do objeto"
automaticamente: se a origem do raio estiver dentro da esfera, `t1` é negativo e usas `t2`.

A **normal** no ponto de impacto `P` é `normalize(P - centro)`.

### Plano

Plano definido por um ponto `Q` e uma normal `n` (normalizada). Interseção:

```
denom = dot(n, dir)
se |denom| muito pequeno (~1e-6): raio paralelo ao plano, sem interseção
t = dot(Q - origem, n) / denom
válido se t > epsilon (evita "self-intersection" no próprio ponto de origem)
```

A normal no ponto de impacto é sempre `n` (ou `-n`, dependendo de que lado o raio vem —
importante para shading: usa a normal que aponta contra a direção do raio,
`dot(n, dir) < 0 ? n : -n`).

## Exemplo

```c
typedef struct s_hit
{
    double  t;
    t_vec3  point;
    t_vec3  normal;
    t_vec3  color;
}   t_hit;

int hit_sphere(t_ray ray, t_sphere *sp, t_hit *hit)
{
    t_vec3  oc;
    double  a, b, c, disc, t;

    oc = vec3_sub(ray.origin, sp->center);
    a = vec3_dot(ray.dir, ray.dir);
    b = 2.0 * vec3_dot(oc, ray.dir);
    c = vec3_dot(oc, oc) - sp->radius * sp->radius;
    disc = b * b - 4 * a * c;
    if (disc < 0)
        return (0);
    t = (-b - sqrt(disc)) / (2 * a);
    if (t < EPSILON)
        t = (-b + sqrt(disc)) / (2 * a);
    if (t < EPSILON)
        return (0);
    hit->t = t;
    hit->point = vec3_add(ray.origin, vec3_scale(ray.dir, t));
    hit->normal = vec3_normalize(vec3_sub(hit->point, sp->center));
    hit->color = sp->color;
    return (1);
}

int hit_plane(t_ray ray, t_plane *pl, t_hit *hit)
{
    double  denom;
    double  t;
    t_vec3  n;

    denom = vec3_dot(pl->normal, ray.dir);
    if (fabs(denom) < EPSILON)
        return (0);
    t = vec3_dot(vec3_sub(pl->point, ray.origin), pl->normal) / denom;
    if (t < EPSILON)
        return (0);
    hit->t = t;
    hit->point = vec3_add(ray.origin, vec3_scale(ray.dir, t));
    n = pl->normal;
    if (vec3_dot(n, ray.dir) > 0)
        n = vec3_scale(n, -1);
    hit->normal = n;
    hit->color = pl->color;
    return (1);
}
```

Define `EPSILON` como algo tipo `1e-4` — evita "shadow acne" e auto-interseções.

## Exercício

1. Implementa `hit_sphere` e `hit_plane`.
2. Testa `hit_sphere` com: raio de `(0,0,-10)` na direção `(0,0,1)` contra esfera
   centro `(0,0,0)` raio `1`. Deve dar `t = 9` (toca em `z=-1`) e normal `(0,0,-1)`.
3. Testa `hit_plane` com: raio de `(0,5,0)` na direção `(0,-1,0)` contra plano
   ponto `(0,0,0)` normal `(0,1,0)`. Deve dar `t = 5`, ponto `(0,0,0)`.
4. Testa o caso "raio não atinge nada": direção que se afasta do objeto → deve
   retornar `0`.
5. **Critério de sucesso**: os três casos acima batem certo numericamente antes de
   ligares isto ao loop de renderização. Só depois de teres estes três casos a passar
   é que vale a pena tentar ver a primeira imagem no ecrã (podes adiantar o módulo 8
   rapidamente só para "ver algo" e voltar aqui, se preferires — mas confirma os números
   primeiro).

Segue para `05_intersecoes_cilindro.md`.
