# Módulo 2 — Parsing do ficheiro `.rt`

## Conceito

O programa recebe como argumento um ficheiro `.rt` com linhas do tipo:

```
A 0.2 255,255,255
C -50,0,20 0,0,1 70
L -40,0,30 0.7 255,255,255
pl 0,0,0 0,1.0,0 255,0,225
sp 0,0,20 20 255,0,0
cy 50.0,0.0,20.6 0,0,1.0 14.2 21.42 10,0,255
```

Regras importantes do subject a respeitar no parser:

- `A` e `C` (maiúsculas simples) só podem aparecer **uma vez** na cena — valida isso.
- Identificadores podem ter 1 ou 2 caracteres (`A`, `C`, `L`, `sp`, `pl`, `cy`).
- Espaços/linhas em branco extra devem ser tolerados.
- Qualquer erro de formato → `"Error\n"` + mensagem explicativa, e sair (`exit`) de forma
  limpa, **sem leaks** mesmo no caminho de erro (já pensa nisto agora, não depois).
- Vetores normalizados (eixo do cilindro, normal do plano, orientação da câmara) devem
  ser validados como estando entre -1 e 1 em cada componente, e idealmente confirmar que
  o comprimento é ~1 (ou normalizar tu mesmo defensivamente).

## Estratégia recomendada

1. **Ler o ficheiro** linha a linha (`get_next_line`, se já tiveres do libft/GNL).
2. **Tokenizar** cada linha por espaços (cuidado com múltiplos espaços seguidos).
3. **Identificar o tipo** pelo primeiro token (`A`, `C`, `L`, `sp`, `pl`, `cy`).
4. **Validar a contagem de tokens** esperada para esse tipo.
5. **Parsear cada campo**: coordenadas `x,y,z` (split por vírgula), cor `r,g,b`,
   números decimais.
6. **Preencher a struct** `t_scene` correspondente.
7. No fim, validar campos obrigatórios (tem de haver exatamente 1 `A` e 1 `C`, pelo menos
   1 `L`, e ao menos... na prática podes aceitar cenas sem objetos, mas valida o resto).

## Exemplo (esqueleto)

```c
typedef struct s_scene
{
    int         has_ambient;
    int         has_camera;
    double      ambient_ratio;
    t_vec3      ambient_color;
    t_vec3      cam_pos;
    t_vec3      cam_dir;
    double      cam_fov;
    t_light     *lights;   // lista ligada, podes ter várias no bónus
    t_object    *objects;  // lista ligada: esferas, planos, cilindros
}   t_scene;

int parse_line(char *line, t_scene *scene)
{
    char **tokens;

    tokens = ft_split_ws(line); // o teu split tolerante a espaços múltiplos
    if (!tokens || !tokens[0])
        return (free_tokens(tokens), 0); // linha vazia, ignora
    if (!ft_strcmp(tokens[0], "A"))
        return (parse_ambient(tokens, scene));
    if (!ft_strcmp(tokens[0], "C"))
        return (parse_camera(tokens, scene));
    if (!ft_strcmp(tokens[0], "L"))
        return (parse_light(tokens, scene));
    if (!ft_strcmp(tokens[0], "sp"))
        return (parse_sphere(tokens, scene));
    if (!ft_strcmp(tokens[0], "pl"))
        return (parse_plane(tokens, scene));
    if (!ft_strcmp(tokens[0], "cy"))
        return (parse_cylinder(tokens, scene));
    return (error_exit("Unknown element identifier"));
}
```

```c
int parse_vec3(char *str, t_vec3 *out)
{
    char    **parts;

    parts = ft_split(str, ',');
    if (!parts || !parts[0] || !parts[1] || !parts[2] || parts[3])
        return (free_split(parts), 0);
    if (!is_valid_double(parts[0]) || !is_valid_double(parts[1])
        || !is_valid_double(parts[2]))
        return (free_split(parts), 0);
    out->x = ft_atof(parts[0]);
    out->y = ft_atof(parts[1]);
    out->z = ft_atof(parts[2]);
    return (free_split(parts), 1);
}
```

Nota: `is_valid_double` é teu — tens de validar manualmente (dígitos, um único `.`,
sinal opcional no início) porque não podes confiar em `atof` para detetar erros de
formato silenciosamente.

## Exercício

1. Implementa `parse_vec3` e testa com strings: `"0,0,1"` (válido), `"0,0"` (inválido,
   faltam campos), `"a,0,1"` (inválido, não numérico), `"1.5,-2.3,0.0"` (válido).
2. Implementa `parse_color` (mesma lógica, mas valida intervalo `[0,255]` e são inteiros).
3. Implementa `parse_ambient`, que:
   - Rejeita se `A` já tiver sido definido antes (`scene->has_ambient`).
   - Valida ratio em `[0.0, 1.0]`.
   - Preenche `ambient_color`.
4. **Critério de sucesso**: cria 3 ficheiros `.rt` de teste — um válido, um com `A`
   duplicado, um com ratio fora do intervalo — e confirma que o teu parser aceita o
   primeiro e rejeita os outros dois com mensagem clara, sem crash nem leak (corre com
   `valgrind` ou equivalente).

Segue depois para `03_camera_rays.md`.
