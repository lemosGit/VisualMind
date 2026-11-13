# Módulo 8 — Janela com MiniLibX

## Conceito

Até aqui tudo foi matemática pura, testável sem gráficos. Agora ligas isso a uma
janela real. O subject exige:

- ESC fecha a janela e termina o programa de forma limpa (sem leaks).
- Clicar no X (botão de fechar) também termina de forma limpa.
- Usar imagens da MLX (buffer de pixels) é fortemente recomendado — muito mais
  rápido que `mlx_pixel_put` pixel a pixel.

### Fluxo típico

1. `mlx_init()` → ponteiro `mlx`.
2. `mlx_new_window(mlx, largura, altura, titulo)` → ponteiro `win`.
3. `mlx_new_image(mlx, largura, altura)` → ponteiro `img`.
4. `mlx_get_data_addr(img, &bpp, &line_len, &endian)` → buffer onde escreves os pixels.
5. Escreves cada pixel (RGB do teu render) diretamente nesse buffer, calculando o
   offset com `line_len` e `bpp`.
6. `mlx_put_image_to_window(mlx, win, img, 0, 0)` → mostra a imagem completa de uma vez.
7. Hooks de eventos: `mlx_hook` para teclado e para o botão de fechar.
8. `mlx_loop(mlx)` → mantém a janela viva.

## Exemplo

```c
#define WIDTH  800
#define HEIGHT 600

typedef struct s_img
{
    void    *img;
    char    *addr;
    int     bpp;
    int     line_len;
    int     endian;
}   t_img;

void    my_pixel_put(t_img *img, int x, int y, int color)
{
    char    *dst;

    if (x < 0 || x >= WIDTH || y < 0 || y >= HEIGHT)
        return ;
    dst = img->addr + (y * img->line_len + x * (img->bpp / 8));
    *(unsigned int *)dst = color;
}

int color_to_int(t_vec3 c) // c em [0,1]
{
    int r, g, b;

    r = (int)(fmin(1.0, c.x) * 255);
    g = (int)(fmin(1.0, c.y) * 255);
    b = (int)(fmin(1.0, c.z) * 255);
    return ((r << 16) | (g << 8) | b);
}

void    render_scene(t_data *data)
{
    int     x, y;
    t_ray   ray;
    t_hit   hit;
    t_vec3  color;

    y = -1;
    while (++y < HEIGHT)
    {
        x = -1;
        while (++x < WIDTH)
        {
            ray.origin = data->scene.camera.pos;
            ray.dir = camera_get_ray_dir(&data->scene.camera, x, y,
                    WIDTH, HEIGHT);
            if (scene_intersect(&data->scene, ray, &hit))
                color = compute_lighting(&data->scene, &hit, ray);
            else
                color = (t_vec3){0, 0, 0}; // background: preto ou cor à escolha
            my_pixel_put(&data->img, x, y, color_to_int(color));
        }
    }
    mlx_put_image_to_window(data->mlx, data->win, data->img.img, 0, 0);
}

int close_window(t_data *data)
{
    // liberta tudo o que alocaste (cenas, listas ligadas, imagem MLX, etc.)
    free_scene(&data->scene);
    mlx_destroy_image(data->mlx, data->img.img);
    mlx_destroy_window(data->mlx, data->win);
    exit(0);
}

int key_hook(int keycode, t_data *data)
{
    if (keycode == KEY_ESC) // 65307 no Linux/X11, confere no teu ambiente
        close_window(data);
    return (0);
}
```

No `main`:

```c
data.mlx = mlx_init();
data.win = mlx_new_window(data.mlx, WIDTH, HEIGHT, "miniRT");
data.img.img = mlx_new_image(data.mlx, WIDTH, HEIGHT);
data.img.addr = mlx_get_data_addr(data.img.img, &data.img.bpp,
        &data.img.line_len, &data.img.endian);
render_scene(&data);
mlx_hook(data.win, 2, 1L << 0, key_hook, &data);       // KeyPress
mlx_hook(data.win, 17, 1L << 17, close_window, &data); // DestroyNotify (botão X)
mlx_loop(data.mlx);
```

## Exercício

1. Faz um teste mínimo: janela que pinta tudo de uma cor sólida, sem raytracing
   ainda, só para confirmares que a MLX está a funcionar no teu ambiente e que
   ESC/X fecham limpo.
2. Liga o `render_scene` real (usando os módulos 1–7) e renderiza a cena de exemplo
   do subject (a que está no PDF, com 1 esfera, 1 plano, 1 cilindro).
3. **Critério de sucesso**: vês esfera, plano e cilindro na imagem, com sombreamento
   visível (mais claro perto da luz, mais escuro longe), sombras a aparecer, e a
   janela fecha sem crash tanto por ESC como pelo X. Corre com um verificador de
   memória para confirmar zero leaks no caminho de fecho.

Segue para `09_erros_e_norm.md` antes de avançares para o bónus.
