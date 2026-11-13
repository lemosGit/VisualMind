# Módulo 11 — README e Submissão

## Conceito

O subject exige um `README.md` na raiz do repositório com estrutura específica.
Não é opcional nem cosmético — faz parte da nota.

Requisitos obrigatórios:
- **Primeira linha em itálico**, exatamente:
  `*This project has been created as part of the 42 curriculum by <login1>[, <login2>...].*`
- Secção **Description**: o que é o projeto, objetivo, visão geral breve.
- Secção **Instructions**: compilação, instalação, execução.
- Secção **Resources**: referências clássicas (docs, artigos, tutoriais) + descrição
  de como usaste IA — para que tarefas, em que partes do projeto.
- Escrito em inglês (o README, não necessariamente os teus commits/comentários).

## Modelo de README

```markdown
*This project has been created as part of the 42 curriculum by <teu_login>.*

# miniRT

## Description

miniRT is a simplified ray tracer written in C using MiniLibX. It renders scenes
described in a custom `.rt` text format, supporting spheres, planes, and cylinders,
with ambient and diffuse lighting, hard shadows, and object/camera transformations.
The goal of this project is to implement the core mathematics of ray tracing
(vector algebra, ray-object intersection, Phong-style lighting) from scratch, without
relying on any graphics or ray tracing library beyond MiniLibX for windowing.

## Features

- Mandatory: sphere, plane, and cylinder primitives with correct inside/outside
  handling, resizable properties (sphere diameter, cylinder width/height),
  translation and rotation of objects/camera, ambient + diffuse lighting, hard
  shadows, clean exit on ESC and window close.
- Bonus: [lista o que implementaste — specular reflection, checkerboard pattern,
  multiple colored lights, cone primitive, procedural bump mapping, etc.]

## Instructions

### Build

    make        # mandatory part
    make bonus  # bonus part (includes _bonus.c/h files)

### Run

    ./miniRT scenes/<file>.rt

### Scene file format

See `scenes/` for example `.rt` files covering each primitive individually and a
full combined scene. Format details: [breve resumo ou link para o subject/PDF].

### Controls

- `ESC` closes the window and exits cleanly.
- Clicking the window's close button also exits cleanly.

## Resources

- Scratchapixel, "Introduction to Ray Tracing" — https://www.scratchapixel.com
- Peter Shirley, "Ray Tracing in One Weekend"
- MiniLibX documentation (42 School internal docs)
- [outros artigos/tutoriais que realmente usaste]

### AI usage

AI assistance (Claude) was used for: [sê específico e honesto, por exemplo:]
- Explaining and deriving the ray-cylinder and ray-cone intersection formulas
  (math derivation, not code generation).
- Reviewing parser edge cases for the `.rt` format.
- Drafting this README structure.
All core implementation (structs, parsing logic, rendering loop, MLX integration)
was written and debugged by the author(s).
```

## Cenas de teste a incluir em `scenes/`

Organiza pelo menos:
- Um `.rt` por primitiva isolada (`only_sphere.rt`, `only_plane.rt`, `only_cylinder.rt`).
- Um `.rt` combinando as três com sombras cruzadas visíveis.
- Um `.rt` testando limites (FOV extremos: perto de 0 e perto de 180; objetos muito
  grandes/pequenos; câmara dentro de uma esfera para testar o "de dentro para fora").
- Se fizeste bónus: uma cena por bónus (`bonus_checkerboard.rt`,
  `bonus_multi_light.rt`, `bonus_specular.rt`, `bonus_cone.rt`).
- Uma pasta `scenes/errors/` com ficheiros inválidos para testar o teu tratamento
  de erros durante a defesa (útil para ti e para quem te avalia).

## Exercício final

1. Escreve o README completo seguindo o modelo acima, preenchido com os teus dados
   reais e o que efetivamente implementaste.
2. Organiza a pasta `scenes/` conforme a lista acima.
3. Revê o projeto inteiro contra a checklist do `09_erros_e_norm.md` mais uma vez —
   é normal teres introduzido pequenas regressões durante o bónus.
4. **Critério de sucesso**: alguém que nunca viu o projeto consegue, só lendo o
   README, compilar, correr e perceber o que está a ver — esse é o teste real do
   subject para esta secção.

Fim do guia. Voltar ao índice: `00_GUIA_GERAL.md`.
