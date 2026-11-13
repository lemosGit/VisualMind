# Módulo 6 — Transformações: Translação e Rotação

## Conceito

O subject pede para poderes aplicar translação e rotação a **objetos, luzes e câmara**
(exceto esferas e luzes, que não rodam — faz sentido, uma esfera é simétrica e uma luz
pontual não tem "orientação").

Na prática, com a abordagem deste guia (intersetar objetos diretamente em coordenadas
do mundo), não precisas necessariamente de matrizes de transformação completas: já
estás a guardar `center`/`point`/`axis` diretamente no espaço do mundo. Ou seja:

- **Translação** = já é suportada de forma trivial: é só o campo `center`/`point`
  da struct do objeto. Mover o objeto = mudar essas coordenadas. Não precisas de
  código extra além do que já tens.
- **Rotação** = relevante para o **eixo do cilindro** e a **normal do plano**
  (ambos já são vetores livres, dados diretamente no `.rt` — rodar o objeto é,
  na prática, dar-lhe um vetor de eixo/normal diferente). Onde a rotação really
  importa é se quiseres implementar rotação **em runtime** (ex.: bónus de animação,
  ou se quiseres uma representação interna tipo "objeto + matriz de rotação" para
  facilitar UI/testes).

Se o teu approach for "tudo já vem definido em coordenadas do mundo no `.rt`", a
rotação/translação já está coberta pelo próprio formato do ficheiro. Mas é bom teres
as funções de rotação prontas, para:
1. Facilitar cenas de teste (rodar um objeto programaticamente sem editar o `.rt` à mão).
2. Suportar corretamente a rotação da **câmara** (o vetor `forward` já rege isso —
   módulo 3 já trata este caso).

### Matriz de rotação em torno de um eixo arbitrário (Rodrigues)

```
rotacionar(v, eixo_normalizado k, angulo θ):
v_rot = v*cos(θ) + cross(k, v)*sin(θ) + k*dot(k, v)*(1 - cos(θ))
```

Isto é a fórmula de rotação de Rodrigues — útil se quiseres rodar um vetor qualquer
em torno de um eixo qualquer sem construir uma matriz 3x3 explícita.

## Exemplo

```c
t_vec3  vec3_rotate(t_vec3 v, t_vec3 axis, double angle_rad)
{
    t_vec3  term1;
    t_vec3  term2;
    t_vec3  term3;

    axis = vec3_normalize(axis);
    term1 = vec3_scale(v, cos(angle_rad));
    term2 = vec3_scale(vec3_cross(axis, v), sin(angle_rad));
    term3 = vec3_scale(axis, vec3_dot(axis, v) * (1 - cos(angle_rad)));
    return (vec3_add(vec3_add(term1, term2), term3));
}
```

## Exercício

1. Implementa `vec3_rotate`.
2. Testa: rodar `(1,0,0)` em torno do eixo `(0,0,1)` por 90° deve dar
   aproximadamente `(0,1,0)`.
3. Usa esta função para escrever um pequeno gerador de cenas de teste: um script/
   função que gera 8 posições de um cilindro rodado em torno da origem (rotações de
   45° em 45°), útil para testares visualmente a tua implementação do módulo 5.
4. **Critério de sucesso**: consegues gerar e carregar essas 8 variações e todas
   renderizam sem crash (mesmo que a imagem ainda não esteja completa, porque
   ainda faltam os módulos de janela/luz).

Segue para `07_iluminacao.md`.
