# Módulo 10 — Bónus

> Lembrete do subject: bónus só conta se o mandatory estiver **perfeito**. Não avances
> para aqui sem teres passado o módulo 9 por completo.

Cada bónus abaixo é independente — podes escolher a ordem, mas a sugerida (mais fácil
→ mais difícil) é: checkerboard → multi-luzes coloridas → specular → objeto extra →
bump mapping.

## 10.1 — Color disruption: padrão xadrez (checkerboard)

**Conceito**: em vez de uma cor sólida, a cor do objeto depende da posição do ponto de
impacto, alternando entre duas cores num padrão de tabuleiro.

Para um plano (mais simples, 2D):
```
tamanho_quadrado = 2.0 // ajusta à escala da tua cena
u = floor(ponto.x / tamanho_quadrado)
v = floor(ponto.z / tamanho_quadrado)
cor = ((int)(u + v) % 2 == 0) ? cor_a : cor_b
```

Para esfera/cilindro, usa coordenadas UV (latitude/longitude para esfera, ângulo em
torno do eixo + altura para cilindro) em vez de `x`/`z` diretos.

**Exercício**: aplica isto ao plano primeiro (mais fácil de validar visualmente),
depois estende à esfera.

## 10.2 — Luzes coloridas e múltiplas

**Conceito**: já preparaste isto no módulo 2 (`t_light` como lista ligada) e no módulo 7
(`compute_lighting` já itera `while (light)`). O que falta:
- Usar a cor da luz (não só branco) no cálculo do diffuse:
  `diffuse_contrib = cor_objeto * cor_luz_normalizada * light->brightness * diff`.
- Permitir múltiplas linhas `L` no `.rt` (o subject já assume isto no bónus — o
  identificador `L` não é maiúscula-única como `A`/`C`).

**Exercício**: cria uma cena com 2 luzes de cores diferentes (ex. uma azulada, uma
avermelhada) a iluminar a mesma esfera de lados opostos, e confirma que as duas
metades da esfera mostram tons diferentes.

## 10.3 — Specular (Phong completo)

**Conceito**: reflexo especular simula o "brilho" da luz refletida diretamente para
a câmara.

```
R = reflect(-L, normal) = 2 * dot(normal, L) * normal - L
V = normalize(origem_camara - ponto_impacto)
spec_factor = max(0, dot(R, V)) ^ shininess   // shininess ex. 32
specular_contrib = cor_luz * light->brightness * spec_factor
```

Soma isto ao `ambient + diffuse` já existente. `shininess` alto = brilho pequeno e
intenso (metal polido); baixo = brilho largo e suave (plástico fosco).

**Exercício**: implementa e testa numa esfera única com uma luz — deves ver um ponto
de brilho branco/claro que se desloca conforme moves a câmara ou a luz.

## 10.4 — Segundo objeto de 2º grau (ex. cone)

**Conceito**: um cone infinito de vértice `V`, eixo `Ax`, ângulo `θ` satisfaz:

```
dado ponto P no cone: dot(P - V, Ax)^2 = |P - V|^2 * cos(θ)^2
```

Substituindo `P(t) = origem + t*dir`, obténs de novo uma quadrática em `t` (mais
elaborada que a da esfera, porque `Ax` entra nos termos). Estratégia:

```
CO = origem - V
dv  = dot(dir, Ax)
cov = dot(CO, Ax)
cos2 = cos(θ)^2

a = dv*dv - cos2
b = 2 * (dv*cov - dot(dir, CO)*cos2)
c = cov*cov - dot(CO, CO)*cos2
```

Resolve a quadrática como na esfera, e depois recorta pela altura desejada do cone
(mesma lógica do módulo 5 para limitar o cilindro em altura).

**Exercício**: implementa `hit_cone` e testa com vértice na origem, eixo `(0,1,0)`,
ângulo 30°, altura 5. Confirma visualmente a forma cónica.

## 10.5 — Bump mapping

**Conceito**: perturbar a normal usada no shading com base numa textura (ou função
procedural), sem alterar a geometria real — cria a ilusão de relevo.

Abordagem simples procedural (sem carregar imagem): usa uma função de ruído baseada
na posição do ponto de impacto para perturbar a normal:

```
perturbacao = (ruido(P.x*escala), ruido(P.y*escala), ruido(P.z*escala)) * intensidade
normal_perturbada = normalize(normal + perturbacao)
```

Se quiseres ir mais longe (textura real tipo mapa terrestre, como já exploraste
antes), precisas de coordenadas UV consistentes por objeto e de leitura de uma
imagem via MLX (`mlx_xpm_file_to_image` ou PNG via biblioteca externa, justifica na
defesa).

**Exercício**: começa pela versão procedural simples numa esfera, confirma que o
sombreamento muda de forma "orgânica" em vez de liso antes de tentares texturas reais.

## Antes de submeter os bónus

- Confirma que os ficheiros de bónus estão separados (`*_bonus.c/h`) e só entram
  na compilação via `make bonus`.
- Corre a Norm outra vez sobre estes ficheiros — contam para a avaliação.
- Documenta no README (módulo 11) exatamente que bónus implementaste e como testá-los.
