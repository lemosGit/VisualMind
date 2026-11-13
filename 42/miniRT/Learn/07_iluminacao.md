# Módulo 7 — Iluminação: Ambient, Diffuse e Sombras

## Conceito

O subject exige, no mandatory: **ambient lighting** (objetos nunca totalmente escuros),
**diffuse lighting** (Lambert), e **hard shadows** (sombras duras, sim/não, sem
penumbra). Specular fica para o bónus (Phong completo).

### Ambient

Cor constante aplicada a tudo, independente de posição/normal:

```
ambient_contrib = cor_objeto * ambient_ratio * ambient_color_normalizada
```

(`ambient_color_normalizada` = a cor RGB da luz ambiente dividida por 255, para ficar
em `[0,1]`.)

### Diffuse (Lambert)

Para cada luz, calcula quanto ela ilumina o ponto, proporcional ao ângulo entre a
normal da superfície e a direção da luz:

```
L = normalize(posicao_luz - ponto_impacto)
diffuse_factor = max(0, dot(normal, L))
diffuse_contrib = cor_objeto * luz_brilho * diffuse_factor
```

### Sombra dura

Antes de aplicar o diffuse de uma luz, lança um **raio de sombra** do ponto de impacto
até à luz. Se esse raio intersetar qualquer objeto **antes** de chegar à luz, o ponto
está na sombra dessa luz específica (não conta o diffuse dela, mas o ambient continua).

```
shadow_ray = origem: ponto_impacto + normal * EPSILON (evita self-shadow)
             direção: L
dist_ate_luz = length(posicao_luz - ponto_impacto)

para cada objeto na cena:
    se hit_qualquer(shadow_ray, objeto, &shadow_hit) e shadow_hit.t < dist_ate_luz:
        está na sombra desta luz -> pula o diffuse dela
```

**Importante**: desloca a origem do raio de sombra ligeiramente ao longo da normal
(por `EPSILON`) para evitar que o próprio objeto se autointersete por erro de
arredondamento de ponto flutuante ("shadow acne").

### Combinar tudo

```
cor_final = ambient_contrib
para cada luz não bloqueada:
    cor_final += diffuse_contrib(luz)
cor_final = clamp(cor_final, 0, 1)   // depois converter para 0-255
```

## Exemplo

```c
t_vec3  compute_lighting(t_scene *scene, t_hit *hit, t_ray incoming_ray)
{
    t_vec3  color;
    t_light *light;
    t_vec3  shadow_origin;
    t_vec3  L;
    double  dist_to_light;
    double  diff;

    color = vec3_scale(hit->color,
            scene->ambient_ratio); // simplificado: assume ambient_color branca
    shadow_origin = vec3_add(hit->point, vec3_scale(hit->normal, EPSILON));
    light = scene->lights;
    while (light)
    {
        L = vec3_sub(light->pos, hit->point);
        dist_to_light = vec3_length(L);
        L = vec3_normalize(L);
        if (!in_shadow(scene, shadow_origin, L, dist_to_light))
        {
            diff = fmax(0.0, vec3_dot(hit->normal, L));
            color = vec3_add(color,
                    vec3_scale(hit->color, diff * light->brightness));
        }
        light = light->next;
    }
    return (vec3_clamp01(color));
}
```

## Exercício

1. Implementa `in_shadow` (percorre todos os objetos da cena com um raio a partir de
   `shadow_origin` na direção `L`, até `dist_to_light`).
2. Implementa `compute_lighting` como acima.
3. Testa com uma cena de 1 esfera + 1 plano + 1 luz posicionada de forma a que a
   esfera projete sombra visível no plano. Confirma visualmente (quando tiveres o
   módulo 8 pronto) que a sombra aparece do lado oposto à luz.
4. Testa o caso extremo: luz diretamente atrás do objeto em relação à câmara —
   a face voltada para a câmara deve ficar só com ambient (diffuse = 0, porque
   `dot(normal, L)` é negativo, e por isso é "clampado" a 0).
5. **Critério de sucesso**: nenhum objeto fica 100% preto (ambient garante isso), e
   sombras aparecem no lado certo.

Segue para `08_minilibx_janela.md`.
