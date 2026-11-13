# Tarefas — Bónus

> Só começar depois de `02_tarefas_mandatory.md` estar 100% fechado e revisto (P2).
> Lembrete do subject: se o mandatory não estiver perfeito, o bónus é ignorado —
> não vale a pena arriscar pontos do mandatory por avançar cedo demais.

Divisão sugerida: Dev A fica com os bónus mais "geométricos/matemáticos" (consistente
com o papel de Motor), Dev B com os mais "visuais/sistema" (consistente com o papel de
Render). Ajustem livremente por interesse pessoal — o importante é que cada bónus tenha
**um responsável claro e uma cena de teste própria**.

---

## Dev A

### A10 — Specular (Phong completo)
- **Tarefa**: Implementar reflexão especular em `compute_lighting` (reflect vector,
  `dot(R,V)^shininess`), somado ao ambient+diffuse já existente (módulo 10.3).
- **Objetivo**: Cumprir o bónus "Add specular reflection to achieve a full Phong
  reflection model".
- **Entrega**: `scenes/bonus_specular.rt` com 1 esfera + 1 luz, mostrando um ponto de
  brilho branco nítido que se desloca ao mover a luz.

### A11 — Segundo objeto de 2º grau (cone)
- **Tarefa**: Implementar `hit_cone` (módulo 10.4), incluindo recorte por altura, e
  o parsing correspondente no `.rt` (novo identificador, ex. `co`).
- **Objetivo**: Cumprir o bónus "One other second-degree object".
- **Entrega**: `scenes/bonus_cone.rt` renderizando um cone reconhecível, com
  sombreamento e sombra corretos (reaproveita B7).

---

## Dev B

### B10 — Checkerboard
- **Tarefa**: Implementar padrão de tabuleiro no plano (e depois esfera, se sobrar
  tempo) via coordenadas UV (módulo 10.1).
- **Objetivo**: Cumprir o bónus "Color disruption: checkerboard pattern".
- **Entrega**: `scenes/bonus_checkerboard.rt` com plano em xadrez claramente visível.

### B12 — Luzes coloridas e múltiplas
- **Tarefa**: Usar a cor de cada luz no cálculo do diffuse/specular e suportar
  múltiplas linhas `L` no `.rt` (módulo 10.2).
- **Objetivo**: Cumprir o bónus "Colored and multi-spot lights".
- **Entrega**: `scenes/bonus_multi_light.rt` com 2 luzes de cores diferentes
  iluminando a mesma esfera de lados opostos, com tons visivelmente distintos.

### B13 — Bump mapping procedural
- **Tarefa**: Perturbar a normal no shading com uma função de ruído baseada na
  posição do ponto de impacto (módulo 10.5, versão procedural).
- **Objetivo**: Cumprir o bónus "Handle bump map textures" na sua forma mais simples
  aceitável.
- **Entrega**: `scenes/bonus_bump.rt` com uma esfera mostrando sombreamento
  "orgânico"/irregular em vez de liso.

---

## [PAR] Fecho do bónus

### P3 — Integração dos bónus com specular + checkerboard + multi-luz simultâneos
- **Tarefa**: Confirmar que os bónus de A10, B10 e B12 funcionam **em conjunto** na
  mesma cena (não só isoladamente).
- **Objetivo**: A correção normalmente testa combinações, não só bónus isolados.
- **Entrega**: `scenes/bonus_full.rt` combinando pelo menos 3 bónus implementados,
  sem crash, sem leak, com Norm limpa nos ficheiros `_bonus.c/h`.

### P4 — Norm e memória no bónus
- **Tarefa**: Repetir a auditoria de A9/B9 sobre todo o código novo de bónus.
- **Objetivo**: Bónus com leak ou erro de Norm pode anular a nota do bónus inteiro.
- **Entrega**: `valgrind` limpo + `norminette` limpo em todos os `*_bonus.c/h`.
