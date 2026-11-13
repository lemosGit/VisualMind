# Módulo 3 — Câmara e Geração de Raios

## Conceito

Ray tracing = para cada pixel da imagem, lançar um raio a partir da câmara e ver com
o que ele colide. Precisas de:

1. Uma **base ortonormal** da câmara: `forward` (a direção `C` dada no ficheiro),
   `right` e `up`, todos perpendiculares entre si.
2. Um **plano de projeção virtual** à distância 1 da câmara, cujo tamanho depende do FOV.
3. Para cada pixel `(px, py)`, calcular a direção do raio que passa por esse pixel.

### Construir a base da câmara

```
forward = normalize(cam_dir)             // dado no .rt
world_up = (0, 1, 0)                     // escolha arbitrária, cuidado com o caso
                                          // forward quase paralelo a world_up
right = normalize(cross(world_up, forward))
up    = cross(forward, right)
```

Caso especial: se `forward` for quase igual a `(0,1,0)` ou `(0,-1,0)`, o cross com
`world_up` dá vetor quase nulo → usa um `world_up` alternativo, ex. `(0,0,1)`, nesse caso.

### Mapear pixel para direção do raio

```
aspect_ratio = largura / altura
scale = tan(fov_em_radianos / 2)

// x, y normalizados em [-1, 1], com correção de aspect ratio
ndc_x = (2 * (px + 0.5) / largura - 1) * aspect_ratio * scale
ndc_y = (1 - 2 * (py + 0.5) / altura) * scale   // y invertido: topo da imagem = y positivo

direcao = normalize(forward + right * ndc_x + up * ndc_y)
```

## Exemplo

```c
typedef struct s_camera
{
    t_vec3  pos;
    t_vec3  forward;
    t_vec3  right;
    t_vec3  up;
    double  fov;
}   t_camera;

void    camera_build_basis(t_camera *cam)
{
    t_vec3  world_up;

    cam->forward = vec3_normalize(cam->forward);
    world_up = (t_vec3){0, 1, 0};
    if (fabs(vec3_dot(cam->forward, world_up)) > 0.999)
        world_up = (t_vec3){0, 0, 1};
    cam->right = vec3_normalize(vec3_cross(world_up, cam->forward));
    cam->up = vec3_cross(cam->forward, cam->right);
}

t_vec3  camera_get_ray_dir(t_camera *cam, int px, int py, int w, int h)
{
    double  aspect;
    double  scale;
    double  ndc_x;
    double  ndc_y;
    t_vec3  dir;

    aspect = (double)w / (double)h;
    scale = tan((cam->fov * M_PI / 180.0) / 2.0);
    ndc_x = (2.0 * (px + 0.5) / w - 1.0) * aspect * scale;
    ndc_y = (1.0 - 2.0 * (py + 0.5) / h) * scale;
    dir = vec3_add(cam->forward,
            vec3_add(vec3_scale(cam->right, ndc_x),
                     vec3_scale(cam->up, ndc_y)));
    return (vec3_normalize(dir));
}
```

## Exercício

1. Implementa `camera_build_basis` e `camera_get_ray_dir`.
2. Testa manualmente: para uma câmara em `(0,0,0)` a olhar para `(0,0,1)` com FOV 90°,
   numa imagem 100x100:
   - O raio do pixel central `(50,50)` deve ser aproximadamente `(0,0,1)`.
   - O raio do pixel `(0,50)` (extremo esquerdo) deve ter componente `x` negativa.
   - O raio do pixel `(50,0)` (topo) deve ter componente `y` positiva.
3. **Critério de sucesso**: imprime os 3 vetores resultantes com `printf` e confirma
   os sinais/ordem de grandeza antes de ligar isto ao MLX. Debugar geometria com
   `printf` é muito mais rápido que debugar via imagem errada no ecrã.

Segue para `04_intersecoes_esfera_plano.md`.
