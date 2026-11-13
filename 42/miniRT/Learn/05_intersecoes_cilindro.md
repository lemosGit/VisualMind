# Módulo 5 — Interseção: Cilindro (a parte mais chata do mandatory)

## Conceito

O cilindro é o objeto mais trabalhoso porque é **três superfícies em uma**: o corpo
lateral (infinito, depois recortado) e as duas tampas (topo e base, que são discos,
ou seja, planos limitados a um raio).

Notação: centro `Ce`, eixo normalizado `Ax`, raio `r` (diâmetro / 2), altura `h`.

### Corpo lateral

A ideia: decompor o vetor `oc = origem - Ce` e a direção `dir` nas componentes
perpendiculares ao eixo (remover a componente paralela ao eixo do cilindro):

```
dir_perp = dir - dot(dir, Ax) * Ax
oc_perp  = oc  - dot(oc, Ax)  * Ax

a = dot(dir_perp, dir_perp)
b = 2 * dot(oc_perp, dir_perp)
c = dot(oc_perp, oc_perp) - r*r

discriminante = b*b - 4ac   (mesma lógica da esfera)
```

Depois de obteres `t`, calculas o ponto de impacto `P` e tens de verificar se está
dentro da **altura** do cilindro (não é infinito):

```
m = dot(P - Ce, Ax)     // projeção ao longo do eixo, medida a partir do centro
válido se -h/2 <= m <= h/2
```

A normal no corpo lateral é a componente perpendicular ao eixo:
`normalize((P - Ce) - m * Ax)`.

### Tampas (topo e base)

Cada tampa é um disco: um plano com normal `Ax` (ou `-Ax`), centrado em
`Ce + Ax * h/2` (topo) e `Ce - Ax * h/2` (base), com raio `r`. Usa a mesma lógica de
`hit_plane` do módulo anterior, e depois valida que a distância do ponto de impacto
ao centro do disco é `<= r`:

```
t_tampa = interseção com o plano (como hit_plane)
P = origem + t_tampa * dir
dist_ao_centro = length(P - centro_da_tampa)
válido se dist_ao_centro <= r
```

### Juntar tudo

`hit_cylinder` testa as 3 superfícies (corpo, tampa de topo, tampa de base) e fica
com o **menor `t` válido** entre as três.

## Exemplo (estrutura, sem código completo — este é o exercício)

```c
typedef struct s_cylinder
{
    t_vec3  center;
    t_vec3  axis;      // normalizado
    double  radius;    // diâmetro / 2
    double  height;
    t_vec3  color;
}   t_cylinder;

int hit_cylinder_body(t_ray ray, t_cylinder *cy, t_hit *hit);
int hit_cylinder_cap(t_ray ray, t_vec3 cap_center, t_vec3 normal,
        double radius, t_hit *hit);
int hit_cylinder(t_ray ray, t_cylinder *cy, t_hit *hit)
{
    t_hit   body, top, bottom;
    int     found;
    t_vec3  top_center, bottom_center;

    found = 0;
    top_center = vec3_add(cy->center, vec3_scale(cy->axis, cy->height / 2));
    bottom_center = vec3_sub(cy->center, vec3_scale(cy->axis, cy->height / 2));
    if (hit_cylinder_body(ray, cy, &body))
        found = keep_closest(hit, &body, found);
    if (hit_cylinder_cap(ray, top_center, cy->axis, cy->radius, &top))
        found = keep_closest(hit, &top, found);
    if (hit_cylinder_cap(ray, bottom_center, vec3_scale(cy->axis, -1),
            cy->radius, &bottom))
        found = keep_closest(hit, &bottom, found);
    return (found);
}
```

`keep_closest` é uma função auxiliar tua que compara `hit->t` atual com o candidato
e só substitui se o candidato for menor (e positivo).

## Exercício

1. Implementa `hit_cylinder_body` seguindo a fórmula acima.
2. Implementa `hit_cylinder_cap` reaproveitando a lógica de `hit_plane` do módulo 4
   (mesma matemática, só acrescenta o teste de distância ao centro do disco).
3. Testa com um cilindro no eixo `(0,0,1)`, centro `(0,0,0)`, raio `1`, altura `4`:
   - Raio vindo de `(0,0,-10)` direção `(0,0,1)` deve atingir a **tampa da base**
     em `z = -2` (não o corpo, porque vem de frente).
   - Raio vindo de `(-10,0,0)` direção `(1,0,0)` deve atingir o **corpo lateral**
     em `x = -1`.
4. **Critério de sucesso**: ambos os casos dão o `t` e a superfície certa (corpo vs.
   tampa). Este é o objeto onde mais se erra por trocar sinais no eixo — confirma
   sempre com `printf` antes de renderizar.

Segue para `06_transformacoes.md`.
