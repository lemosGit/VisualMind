# Guia: System Design e Arquitetura de Front-end Profissional (com IA / Claude)

> Objetivo: ter um processo repetível, passo a passo, para planear e construir interfaces profissionais e escaláveis com **React + Tailwind CSS + Node + pnpm**, de forma que uma IA (Claude) consiga perceber o projeto, seguir convenções e acrescentar novas telas sem quebrar a consistência.

---

## Índice

0. [Princípios](#0-princípios)
1. [Stack recomendada](#1-stack-recomendada)
2. [Fase 0 — Descoberta e briefing](#2-fase-0--descoberta-e-briefing)
3. [Fase 1 — System design do front-end](#3-fase-1--system-design-do-front-end)
4. [Fase 2 — Design tokens e tema](#4-fase-2--design-tokens-e-tema)
5. [Fase 3 — Scaffolding do projeto (script)](#5-fase-3--scaffolding-do-projeto-script)
6. [Fase 4 — Estrutura de diretórios](#6-fase-4--estrutura-de-diretórios)
7. [Fase 5 — Sistema de componentes](#7-fase-5--sistema-de-componentes)
8. [Fase 6 — Layouts, rotas e telas](#8-fase-6--layouts-rotas-e-telas)
9. [Fase 7 — Dados, estado e formulários](#9-fase-7--dados-estado-e-formulários)
10. [Fase 8 — Qualidade: a11y, testes, performance](#10-fase-8--qualidade-a11y-testes-performance)
11. [Documentação para IA: README por pasta + CLAUDE.md](#11-documentação-para-ia-readme-por-pasta--claudemd)
12. [Workflow de trabalho com Claude](#12-workflow-de-trabalho-com-claude)
13. [Checklist: adicionar uma nova tela](#13-checklist-adicionar-uma-nova-tela)
14. [Anti-padrões](#14-anti-padrões)
15. [Roteiro de estudo / exercícios (TODO)](#15-roteiro-de-estudo--exercícios-todo)

---

## 0. Princípios

1. **Decidir antes de codificar.** Cada hora de planeamento evita dias de refactor.
2. **Tokens antes de componentes, componentes antes de telas.** Ordem de baixo para cima: `tokens → primitivos → padrões → features → páginas`.
3. **Uma única fonte de verdade.** Cores, espaçamentos e tipografia vivem em *um* sítio (tokens). Nunca valores soltos (`#3b82f6`, `mt-[13px]`) espalhados.
4. **Feature-first.** Organizar por domínio de negócio (`features/orders`), não por tipo técnico (`components/`, `hooks/` gigantes).
5. **Dependências a apontar numa só direção** (ver §3.4). Camadas de baixo nunca importam das de cima.
6. **Tudo o que a IA precisa saber está escrito no repositório.** Se não está num README/CLAUDE.md, a IA vai adivinhar.
7. **Pequenos passos verificáveis.** Cada passo termina com `pnpm typecheck && pnpm lint && pnpm test` a passar.

---

## 1. Stack recomendada

| Camada | Escolha | Porquê |
|---|---|---|
| Runtime | **Node.js LTS** (fixar em `.nvmrc` / `engines`) | Reprodutibilidade |
| Gestor de pacotes | **pnpm** (+ workspaces se for monorepo) | Rápido, disco eficiente, estrito |
| Linguagem | **TypeScript (strict)** | Contrato claro para humanos e IA |
| UI | **React 19** | Padrão de mercado |
| Build / framework | **Vite** (SPA/dashboards) ou **Next.js** (SEO, SSR, portfólio) | Escolher na Fase 1 |
| Estilos | **Tailwind CSS v4** (config CSS-first com `@theme`) | Tokens nativos em CSS |
| Primitivos acessíveis | **Radix UI** / **shadcn/ui** (código copiado para o repo) | A11y pronta, controlo total |
| Variantes | **class-variance-authority (CVA)** + `tailwind-merge` + `clsx` | Variantes tipadas |
| Ícones | **lucide-react** | Consistente, tree-shakeable |
| Roteamento | **React Router** / **TanStack Router** (Vite) ou App Router (Next) | |
| Dados remotos | **TanStack Query** | Cache, loading/error states |
| Estado global leve | **Zustand** (só quando necessário) | Simples |
| Formulários | **React Hook Form + Zod** | Validação tipada |
| Animação | **Framer Motion** (`motion`) | Já usas no portfólio |
| Testes | **Vitest** + **Testing Library** + **Playwright** (E2E) | |
| Documentação de UI | **Storybook** | Catálogo vivo de componentes |
| Qualidade | **ESLint** + **Prettier** (ou **Biome**), **Husky** + **lint-staged** | |
| i18n (se preciso) | **react-i18next** / **next-intl** | PT/EN |

> **Nota:** versões mudam rápido. Antes de iniciar, confirmar versões atuais na documentação oficial de cada ferramenta e fixar no `package.json`.

---

## 2. Fase 0 — Descoberta e briefing

Antes de qualquer pasta, escrever `docs/00-briefing.md`. A IA usa isto como contexto.

### 2.1 Template do briefing

```md
# Briefing

## Produto
- Nome:
- Problema que resolve:
- Utilizadores (personas) e dispositivos principais (desktop? mobile? POS/touch?):

## Escopo
- Telas MVP (lista):
- Fora do escopo (agora):

## Requisitos não-funcionais
- Idiomas:
- Acessibilidade (alvo WCAG): AA
- Performance (ex.: LCP < 2.5s em 4G):
- Navegadores/dispositivos suportados:
- Offline? Conectividade fraca? (relevante em Angola)

## Identidade visual
- Referências (links/prints):
- Tom (corporativo, tecnológico, minimalista…):
- Modo escuro: sim/não

## Integrações
- API/backend (REST? GraphQL?), autenticação, serviços de terceiros:
```

### 2.2 Inventário de telas e fluxos

Fazer uma tabela antes de desenhar:

| Tela | Rota | Utilizador | Dados necessários | Estados (loading/vazio/erro) | Componentes novos? |
|---|---|---|---|---|---|
| Login | `/login` | todos | — | erro credenciais | Form, Input, Button |
| Dashboard | `/` | gestor | KPIs, lista | skeleton, vazio | Card, Table, Chart |

> **Regra:** toda tela tem pelo menos 4 estados: **ideal, loading, vazio, erro**. Se não estão planeados, vão faltar.

---

## 3. Fase 1 — System design do front-end

### 3.1 Decisões a registar (ADRs)

Criar `docs/adr/0001-xxx.md` para cada decisão importante. Formato curto:

```md
# ADR-0001: Vite SPA em vez de Next.js
- Estado: aceite
- Contexto: dashboard interno, sem SEO, autenticado.
- Decisão: Vite + React Router.
- Consequências: sem SSR; deploy estático; mais simples.
```

Decisões típicas: framework, roteamento, estratégia de dados, estado global, biblioteca de UI, estratégia de testes, monorepo ou não.

### 3.2 Perguntas de system design (responder por escrito)

1. **Renderização:** SPA, SSR, SSG ou híbrido?
2. **Dados:** de onde vêm, com que frequência mudam, precisam de cache/otimistic updates/tempo real?
3. **Estado:** o que é *estado de servidor* (TanStack Query), *estado de UI* (local), *estado global* (Zustand), *estado de URL* (search params)?
4. **Autenticação:** onde guardar tokens (cookie httpOnly preferível), como proteger rotas?
5. **Erros:** boundary global, toasts, páginas 404/500, logging?
6. **Escala da equipa:** quantas pessoas/IA editam em paralelo? → define o rigor dos limites entre módulos.
7. **Design system:** interno ou baseado em shadcn/Radix? Vai ser partilhado por vários apps? → se sim, monorepo com `packages/ui`.

### 3.3 Regra de ouro do estado

```
Dados do servidor     → TanStack Query
Filtros/paginação     → URL (search params)
Formulários           → React Hook Form
UI efémera (modal)    → useState local
Sessão/tema/carrinho  → Zustand / Context (mínimo possível)
```

### 3.4 Camadas e direção das dependências

```
tokens (CSS)
   ↓
primitivos  (components/ui)        ← Button, Input, Dialog (sem lógica de negócio)
   ↓
padrões     (components/patterns)  ← DataTable, PageHeader, EmptyState
   ↓
features    (features/*)           ← regras de negócio, hooks, API de um domínio
   ↓
páginas     (pages/ ou app/)       ← composição de features + layout
```

**Regra:** uma camada só importa de camadas **abaixo**. Features não importam de outras features diretamente (usar `shared/` ou eventos/props). Pode ser imposto com ESLint (`eslint-plugin-boundaries` ou `no-restricted-imports`).

---

## 4. Fase 2 — Design tokens e tema

Os tokens são o coração da consistência. Definir **antes** do primeiro componente.

### 4.1 O que definir

- **Cores:** escala de marca (50–950), neutros, e cores *semânticas* (`background`, `foreground`, `primary`, `muted`, `border`, `destructive`, `success`, `warning`).
- **Tipografia:** famílias, escala de tamanhos, pesos, line-height.
- **Espaçamento:** escala (múltiplos de 4px).
- **Raios, sombras, bordas, z-index, durações de animação, breakpoints.**

> **Regra:** componentes usam **tokens semânticos** (`bg-background`, `text-foreground`), nunca a escala crua (`bg-blue-600`). Assim trocar o tema = trocar variáveis.

### 4.2 Tailwind v4: tokens em CSS (`src/styles/globals.css`)

```css
@import "tailwindcss";

/* 1) Variáveis semânticas (modo claro) */
:root {
  --background: oklch(0.99 0 0);
  --foreground: oklch(0.2 0 0);
  --primary: oklch(0.55 0.2 260);
  --primary-foreground: oklch(0.99 0 0);
  --muted: oklch(0.96 0 0);
  --muted-foreground: oklch(0.5 0 0);
  --border: oklch(0.9 0 0);
  --destructive: oklch(0.58 0.22 27);
  --radius: 0.5rem;
}

/* 2) Modo escuro */
.dark {
  --background: oklch(0.15 0 0);
  --foreground: oklch(0.97 0 0);
  --primary: oklch(0.7 0.17 260);
  --primary-foreground: oklch(0.15 0 0);
  --muted: oklch(0.22 0 0);
  --muted-foreground: oklch(0.7 0 0);
  --border: oklch(0.3 0 0);
  --destructive: oklch(0.65 0.2 27);
}

/* 3) Expor ao Tailwind como utilitários (bg-background, text-primary…) */
@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-border: var(--border);
  --color-destructive: var(--destructive);

  --radius-md: var(--radius);
  --font-sans: "Inter", system-ui, sans-serif;
}

@layer base {
  * { @apply border-border; }
  body { @apply bg-background text-foreground font-sans antialiased; }
}
```

### 4.3 Tema claro/escuro/sistema

Fluxo: guardar preferência em `localStorage` → aplicar classe `dark` no `<html>` **antes** do React montar (evita *flash*).

```ts
// TODO: src/shared/lib/theme.ts
// 1. type Theme = "light" | "dark" | "system"
// 2. getStoredTheme(): lê localStorage ("theme"), default "system"
// 3. applyTheme(theme): se "system", usa matchMedia("(prefers-color-scheme: dark)")
//    e faz document.documentElement.classList.toggle("dark", isDark)
// 4. setTheme(theme): guarda + aplica
// 5. subscrever a mudanças do matchMedia quando theme === "system"
```

```html
<!-- TODO: em index.html, script inline no <head> que lê localStorage
     e aplica a classe "dark" ANTES do bundle carregar. -->
```

### 4.4 Documentar os tokens

Criar `src/styles/README.md` descrevendo cada token e quando usá-lo (ver §11). Opcional: página `/design-tokens` ou Storybook "Foundations" que mostra paleta, tipografia e espaçamentos.

---

## 5. Fase 3 — Scaffolding do projeto (script)

### 5.1 Pré-requisitos

```bash
node -v        # LTS
corepack enable
corepack prepare pnpm@latest --activate
pnpm -v
```

### 5.2 Script de bootstrap (Vite + React + TS + Tailwind v4)

Guardar como `scripts/bootstrap.sh`. Ajustar nomes e versões conforme necessário.

```bash
#!/usr/bin/env bash
set -euo pipefail

APP_NAME="${1:-meu-app}"

# 1) Projeto base
pnpm create vite@latest "$APP_NAME" --template react-ts
cd "$APP_NAME"
pnpm install

# 2) Tailwind v4 (plugin Vite)
pnpm add tailwindcss @tailwindcss/vite

# 3) Utilitários de UI
pnpm add clsx tailwind-merge class-variance-authority lucide-react
pnpm add @radix-ui/react-slot

# 4) Roteamento, dados, forms, estado
pnpm add react-router-dom @tanstack/react-query
pnpm add react-hook-form zod @hookform/resolvers
pnpm add zustand
pnpm add motion

# 5) Qualidade
pnpm add -D vitest @testing-library/react @testing-library/jest-dom @testing-library/user-event jsdom
pnpm add -D eslint prettier prettier-plugin-tailwindcss
pnpm add -D husky lint-staged
pnpm add -D @types/node

# 6) Estrutura de pastas (ver §6)
mkdir -p src/{app,pages,features,components/{ui,patterns,layout},shared/{lib,hooks,config,types},styles,assets}
mkdir -p docs/adr tests/e2e scripts

# 7) README.md em cada pasta principal (conteúdo: ver §11)
for d in src/app src/pages src/features src/components src/components/ui \
         src/components/patterns src/components/layout src/shared \
         src/shared/lib src/shared/hooks src/shared/config src/styles docs tests; do
  [ -f "$d/README.md" ] || printf "# %s\n\nTODO: descrever propósito, regras e exemplos.\n" "$d" > "$d/README.md"
done

# 8) Ficheiros-chave
touch CLAUDE.md docs/00-briefing.md
echo "Bootstrap concluído. Próximo passo: configurar vite.config.ts, tsconfig paths e globals.css (§4, §5.3)."
```

### 5.3 Configuração essencial

**`vite.config.ts`** — plugin Tailwind + alias `@`:

```ts
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tailwindcss from "@tailwindcss/vite";
import path from "node:path";

export default defineConfig({
  plugins: [react(), tailwindcss()],
  resolve: { alias: { "@": path.resolve(__dirname, "./src") } },
});
```

**`tsconfig.app.json`** — `strict` + paths:

```json
{
  "compilerOptions": {
    "strict": true,
    "noUncheckedIndexedAccess": true,
    "baseUrl": ".",
    "paths": { "@/*": ["src/*"] }
  }
}
```

**`package.json` — scripts padrão** (a IA deve conhecê-los):

```json
{
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "preview": "vite preview",
    "typecheck": "tsc --noEmit -p tsconfig.app.json",
    "lint": "eslint .",
    "format": "prettier --write .",
    "test": "vitest run",
    "test:watch": "vitest",
    "check": "pnpm typecheck && pnpm lint && pnpm test"
  },
  "engines": { "node": ">=20" },
  "packageManager": "pnpm@x.y.z"
}
```

> `pnpm check` é o **portão de qualidade**: a IA deve executá-lo no fim de cada tarefa.

### 5.4 Utilitário `cn` (obrigatório)

```ts
// TODO: src/shared/lib/cn.ts
// Combinar clsx + twMerge:
//   export function cn(...inputs: ClassValue[]) { return twMerge(clsx(inputs)); }
```

---

## 6. Fase 4 — Estrutura de diretórios

Estrutura **feature-first** com camadas claras:

```
meu-app/
├─ CLAUDE.md                     # Instruções globais para a IA (§11.2)
├─ README.md                     # Visão geral humana
├─ docs/
│  ├─ README.md
│  ├─ 00-briefing.md
│  ├─ adr/                       # Decisões de arquitetura
│  └─ screens/                   # Specs de telas (opcional)
├─ scripts/                      # bootstrap, geradores
├─ tests/
│  ├─ README.md
│  └─ e2e/                       # Playwright
└─ src/
   ├─ main.tsx                   # Entrada: providers + render
   ├─ app/                       # Composição global
   │  ├─ README.md
   │  ├─ providers.tsx           # QueryClient, Theme, Router…
   │  ├─ router.tsx              # Definição de rotas
   │  └─ error-boundary.tsx
   ├─ pages/                     # 1 ficheiro por rota; só COMPÕE features
   │  ├─ README.md
   │  └─ dashboard/
   │     ├─ dashboard.page.tsx
   │     └─ README.md
   ├─ features/                  # Domínios de negócio
   │  ├─ README.md
   │  └─ orders/
   │     ├─ README.md
   │     ├─ api/                 # chamadas HTTP + schemas Zod
   │     ├─ hooks/               # useOrders, useCreateOrder
   │     ├─ components/          # OrderTable, OrderForm (específicos)
   │     ├─ types.ts
   │     └─ index.ts             # API pública da feature (barrel)
   ├─ components/
   │  ├─ README.md
   │  ├─ ui/                     # Primitivos: button, input, dialog…
   │  ├─ patterns/               # DataTable, PageHeader, EmptyState…
   │  └─ layout/                 # AppShell, Sidebar, Topbar
   ├─ shared/
   │  ├─ lib/                    # cn, formatters, http client, theme
   │  ├─ hooks/                  # hooks genéricos (useDebounce…)
   │  ├─ config/                 # env, constantes, rotas (paths)
   │  └─ types/
   ├─ styles/
   │  ├─ README.md
   │  └─ globals.css             # tokens + base
   └─ assets/                    # imagens, fontes locais
```

### 6.1 Convenções de nomes

| Item | Convenção | Exemplo |
|---|---|---|
| Componentes (ficheiro) | `kebab-case.tsx` | `order-table.tsx` |
| Componentes (símbolo) | `PascalCase` | `OrderTable` |
| Hooks | `use-*.ts` / `useX` | `use-orders.ts` |
| Páginas | `*.page.tsx` | `dashboard.page.tsx` |
| Testes | `*.test.tsx` ao lado do ficheiro | `button.test.tsx` |
| Stories | `*.stories.tsx` | `button.stories.tsx` |
| Constantes | `UPPER_SNAKE` | `API_BASE_URL` |

### 6.2 Barrels (`index.ts`) e API pública

Cada feature expõe **só** o que outros podem usar:

```ts
// TODO: src/features/orders/index.ts
// export { OrderTable } from "./components/order-table";
// export { useOrders } from "./hooks/use-orders";
// export type { Order } from "./types";
// (NÃO exportar detalhes internos)
```

Outros módulos importam `@/features/orders`, **nunca** `@/features/orders/components/...`.

---

## 7. Fase 5 — Sistema de componentes

### 7.1 Taxonomia

| Nível | Pasta | Regras |
|---|---|---|
| **Primitivo** | `components/ui` | Sem lógica de negócio, sem fetch, 100% controlado por props, acessível. |
| **Padrão** | `components/patterns` | Combina primitivos (ex.: `PageHeader`, `DataTable`). Ainda genérico. |
| **Layout** | `components/layout` | Estrutura de página (`AppShell`, `Sidebar`). |
| **Feature** | `features/*/components` | Conhece o domínio (`OrderTable`). |

### 7.2 Anatomia de um primitivo (com CVA)

```tsx
// TODO: src/components/ui/button.tsx
// 1. Importar cva, VariantProps, cn, Slot (Radix) para suportar asChild.
// 2. const buttonVariants = cva("base classes...", {
//      variants: {
//        variant: { default, secondary, outline, ghost, destructive, link },
//        size: { sm, md, lg, icon },
//      },
//      defaultVariants: { variant: "default", size: "md" },
//    })
// 3. interface ButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement>,
//      VariantProps<typeof buttonVariants> { asChild?: boolean; loading?: boolean }
// 4. forwardRef (ou ref como prop em React 19), aplicar cn(buttonVariants(...), className)
// 5. Estados: focus-visible ring, disabled, loading (spinner + aria-busy)
// 6. Usar SOMENTE tokens semânticos: bg-primary, text-primary-foreground…
```

### 7.3 Checklist de um componente "pronto"

- [ ] Props tipadas; `className` aceite e mesclado com `cn`
- [ ] Variantes via CVA (não `if/else` de classes)
- [ ] Estados: hover, focus-visible, active, disabled, loading, error
- [ ] Acessível: roles/aria, teclado, foco visível, contraste AA
- [ ] Responsivo (mobile-first)
- [ ] Funciona em claro e escuro
- [ ] Teste básico + story
- [ ] Documentado no README da pasta (props principais + exemplo)

### 7.4 Ordem de construção do design system (mínimo viável)

1. `Button`, `Input`, `Label`, `Textarea`, `Checkbox`, `Switch`, `Select`
2. `Card`, `Badge`, `Avatar`, `Separator`, `Skeleton`
3. `Dialog`, `Sheet`, `Dropdown`, `Tooltip`, `Tabs`, `Toast`
4. Padrões: `PageHeader`, `EmptyState`, `ErrorState`, `DataTable`, `FormField`
5. Layout: `AppShell` (Sidebar + Topbar + conteúdo), `AuthLayout`

> **Dica com shadcn/ui:** usar a CLI para copiar componentes base para `components/ui` e depois **adaptar aos teus tokens**. O código passa a ser teu.

---

## 8. Fase 6 — Layouts, rotas e telas

### 8.1 Rotas centralizadas

```ts
// TODO: src/shared/config/paths.ts
// export const paths = {
//   home: "/",
//   login: "/login",
//   orders: { list: "/orders", detail: (id: string) => `/orders/${id}` },
// } as const;
// Regra: NUNCA escrever strings de rota soltas nos componentes.
```

### 8.2 Layouts aninhados

```
<RootLayout>            ← providers, error boundary
  <AuthLayout>          ← /login, /register
  <AppShell>            ← autenticado: sidebar + topbar
     <Outlet/>          ← páginas
```

Proteção de rotas num único sítio (um `RequireAuth` no router), não em cada página.

### 8.3 Receita de uma página

```tsx
// TODO: src/pages/orders/orders.page.tsx
// Uma página SÓ compõe. Estrutura sugerida:
//   <PageHeader title="Encomendas" actions={<Button>Nova</Button>} />
//   <OrdersFilters />        // feature, estado na URL
//   <OrdersTable />          // feature, usa useOrders()
// Sem fetch direto, sem regras de negócio, sem classes de cor cruas.
```

### 8.4 Responsividade

- Mobile-first: estilos base = mobile; `md:`/`lg:` ampliam.
- Definir breakpoints e comportamento do `AppShell` (sidebar colapsa em `<lg`).
- Para ecrãs POS/touch: alvos de toque ≥ 44px, sem hover como única interação.

---

## 9. Fase 7 — Dados, estado e formulários

### 9.1 Camada de API por feature

```
features/orders/api/
  ├─ orders.client.ts   # funções fetch tipadas
  ├─ orders.schema.ts   # Zod: valida resposta e formulário
  └─ orders.keys.ts     # query keys centralizadas
```

```ts
// TODO: src/shared/lib/http.ts
// Cliente base: baseURL de env, headers, parse de erro padronizado (ApiError),
// timeout, e ponto único para injetar token/refresh.
```

### 9.2 Hooks de dados

```ts
// TODO: features/orders/hooks/use-orders.ts
// useQuery({ queryKey: ordersKeys.list(filters), queryFn: () => ordersClient.list(filters) })
// Expor { data, isLoading, isError, error, refetch }
// A UI trata SEMPRE: loading → Skeleton, erro → ErrorState, vazio → EmptyState.
```

### 9.3 Formulários

Padrão: **Zod schema → RHF → componente `FormField`** (label + input + erro + descrição, com aria ligado).

```ts
// TODO: features/orders/components/order-form.tsx
// 1. const schema = z.object({ ... })
// 2. useForm({ resolver: zodResolver(schema), defaultValues })
// 3. Submissão com useMutation; desativar botão + loading; toast em sucesso/erro
// 4. Erros de servidor mapeados para campos (setError)
```

### 9.4 Variáveis de ambiente

- Ficheiro `.env.example` versionado; `.env` ignorado.
- Validar env com Zod em `shared/config/env.ts` (falhar cedo se faltar algo).
- Em Vite, só variáveis `VITE_*` chegam ao browser. **Nunca** meter segredos no front-end.

---

## 10. Fase 8 — Qualidade: a11y, testes, performance

### 10.1 Acessibilidade (AA)

- HTML semântico (`<main>`, `<nav>`, `<button>` — não `<div onClick>`).
- Foco visível, ordem de tabulação lógica, `aria-*` só quando o HTML nativo não chega.
- Contraste ≥ 4.5:1 (texto), validado nos dois temas.
- Formulários: `label` associado, mensagens de erro anunciadas (`aria-describedby`, `aria-live`).
- Respeitar `prefers-reduced-motion`.

### 10.2 Pirâmide de testes

| Tipo | Ferramenta | O que cobre |
|---|---|---|
| Unitário | Vitest | `shared/lib`, utilitários, schemas |
| Componente | Testing Library | primitivos e padrões (comportamento, não implementação) |
| Integração | Testing Library + MSW | feature com API simulada |
| E2E | Playwright | fluxos críticos (login, criar encomenda) |

### 10.3 Performance

- Code-splitting por rota (`React.lazy` + `Suspense`).
- Imagens: formatos modernos, `loading="lazy"`, dimensões fixas (evitar CLS).
- Evitar re-renders: estado perto de onde é usado; `memo` só com medição.
- Analisar bundle (`rollup-plugin-visualizer`) antes de lançar.
- Orçamentos: definir limites no briefing e verificar no CI.

### 10.4 CI mínima

```
pnpm install --frozen-lockfile
pnpm typecheck
pnpm lint
pnpm test
pnpm build
```

---

## 11. Documentação para IA: README por pasta + CLAUDE.md

A IA não tem memória do teu projeto entre sessões. **O repositório é a memória.** Regra: cada pasta relevante tem um `README.md` curto e acionável.

### 11.1 Template de README de pasta

```md
# <nome-da-pasta>

## Propósito
Uma ou duas frases: o que vive aqui e o que NÃO vive aqui.

## Regras
- Pode importar de: ...
- Não pode importar de: ...
- Convenções de nomes: ...

## Estrutura
- `ficheiro-a.tsx` — descrição
- `sub-pasta/` — descrição

## Como adicionar um novo item
1. Passo
2. Passo
3. Atualizar este README / barrel / testes

## Exemplo mínimo
(snippet curto de referência)

## Ver também
- ../outra-pasta/README.md
```

> **Manutenção:** se alterares uma convenção, atualiza o README **na mesma alteração**. README desatualizado é pior do que nenhum.

### 11.2 `CLAUDE.md` (raiz) — o "manual do projeto"

Claude Code lê este ficheiro automaticamente no início da sessão. Manter **curto e objetivo**; apontar para os READMEs para detalhe.

```md
# CLAUDE.md

## Projeto
<1–2 frases: o que é, para quem>

## Stack
React 19 + TypeScript strict · Vite · Tailwind v4 (tokens em src/styles/globals.css)
· Radix/shadcn · TanStack Query · RHF + Zod · Vitest · pnpm

## Comandos
- `pnpm dev` · `pnpm check` (typecheck + lint + test) · `pnpm build`
- SEMPRE correr `pnpm check` antes de dar a tarefa por terminada.

## Arquitetura (resumo)
tokens → components/ui → components/patterns → features → pages
Dependências só apontam para baixo. Ver docs/adr/ e src/**/README.md.

## Regras obrigatórias
1. Só tokens semânticos (bg-background, text-foreground…). Proibido hex e `bg-blue-600`.
2. Reutilizar componentes de `components/ui` antes de criar novos.
3. Páginas só compõem; lógica fica em `features/`.
4. Toda tela trata 4 estados: ideal, loading, vazio, erro.
5. Rotas via `shared/config/paths.ts`. Sem strings soltas.
6. Imports via alias `@/`; features só por `@/features/<nome>` (barrel).
7. A11y: HTML semântico, foco visível, contraste AA, funciona em dark mode.
8. Não instalar dependências novas sem justificar e sem perguntar.
9. Ao criar/alterar pastas, atualizar o README correspondente.

## Antes de codificar
- Ler o README da pasta onde vais mexer.
- Se a tarefa for ambígua, perguntar antes de assumir.

## Definition of Done
- [ ] pnpm check passa
- [ ] Estados loading/vazio/erro
- [ ] Dark mode verificado
- [ ] Teste(s) adicionados
- [ ] README/stories atualizados
```

### 11.3 Ficheiros adicionais úteis

- `.claude/commands/` — comandos de projeto reutilizáveis (ex.: `/nova-tela`, `/novo-componente`) com o prompt padrão (ver §12.3).
- `docs/screens/<tela>.md` — spec por tela (objetivo, dados, estados, componentes).
- `.cursorrules` / `AGENTS.md` (opcional) — se usares outras ferramentas, espelhar as regras do `CLAUDE.md`.

---

## 12. Workflow de trabalho com Claude

### 12.1 Ciclo recomendado

```
1. Contexto   → CLAUDE.md + README da pasta + spec da tela
2. Plano      → pedir PLANO primeiro (ficheiros a criar/alterar), sem código
3. Revisão    → aprovar/ajustar o plano
4. Execução   → um passo pequeno de cada vez
5. Verificação→ pnpm check + ver no browser (claro/escuro, mobile)
6. Documentar → atualizar READMEs/ADR/stories
7. Commit     → pequeno, com mensagem clara
```

### 12.2 Ordem de pedidos para um projeto novo

1. "Lê o briefing e propõe a estrutura de pastas e ADRs. Não escrevas código."
2. "Configura Tailwind v4, aliases e `cn`. Mostra o diff."
3. "Cria os tokens (claro/escuro) e a página de fundações para os visualizar."
4. "Cria os primitivos `Button`, `Input`, `Label` seguindo a checklist §7.3."
5. "Cria o `AppShell` responsivo com Sidebar/Topbar e o seletor de tema."
6. "Cria a feature `<x>` com api/hooks/components e a página que a compõe."
7. "Adiciona testes e atualiza os READMEs."

### 12.3 Prompts-modelo

**Nova tela**

```
Cria a tela "<nome>" em /<rota>.
Spec: docs/screens/<nome>.md
Regras: segue CLAUDE.md e o README de src/pages e src/features.
1) Primeiro lista os ficheiros que vais criar/alterar e os componentes existentes
   que vais reutilizar. Espera a minha aprovação.
2) Implementa: loading, vazio, erro e ideal; funciona em dark mode e mobile.
3) Corre pnpm check e mostra o resultado.
4) Atualiza os READMEs afetados.
```

**Novo componente**

```
Cria o componente <Nome> em components/<ui|patterns>.
Segue a checklist §7.3: CVA, tokens semânticos, a11y, story, teste.
Antes, verifica se já existe algo reutilizável. Mostra a API de props antes de implementar.
```

**Revisão**

```
Revê as alterações contra o CLAUDE.md: tokens, camadas/imports, estados, a11y,
duplicação. Lista problemas por severidade, sem alterar nada.
```

### 12.4 Boas práticas ao trabalhar com IA

- **Pedir plano antes do código** em tarefas com mais de 2–3 ficheiros.
- **Passos pequenos**: uma tela/feature por vez, commits frequentes.
- **Dar referências**: "segue o padrão de `features/orders`".
- **Restringir o escopo**: "não alteres `components/ui` nesta tarefa".
- **Pedir evidência**: output de `pnpm check`, screenshots dos estados.
- **Rever sempre o diff.** A IA acelera; a responsabilidade é tua.
- **Se a IA errar uma convenção**, corrige a *regra* no CLAUDE.md/README, não só o código.
- **Contexto limpo**: iniciar sessão nova por tarefa grande; o repo carrega o contexto.

---

## 13. Checklist: adicionar uma nova tela

1. [ ] Criar/atualizar `docs/screens/<tela>.md` (objetivo, dados, estados, ações)
2. [ ] Listar componentes existentes reutilizáveis; só criar novos se necessário
3. [ ] Se for novo domínio: criar `features/<dominio>/` com `README.md`, `api/`, `hooks/`, `components/`, `index.ts`
4. [ ] Definir schemas Zod e query keys
5. [ ] Criar hooks de dados (`useX`)
6. [ ] Criar componentes de feature (tabela, formulário…) com os 4 estados
7. [ ] Criar `pages/<tela>/<tela>.page.tsx` que só compõe
8. [ ] Registar rota em `app/router.tsx` + `shared/config/paths.ts` (+ item de navegação)
9. [ ] Verificar mobile, dark mode e teclado
10. [ ] Testes (componente/integração; E2E se fluxo crítico)
11. [ ] Atualizar READMEs/ADR/stories
12. [ ] `pnpm check` ✅ → commit

---

## 14. Anti-padrões

| ❌ Evitar | ✅ Fazer |
|---|---|
| Hex/`bg-blue-600` direto nos componentes | Tokens semânticos |
| Pasta `components/` com 80 ficheiros misturados | Camadas `ui/patterns/layout` + features |
| `useEffect` + `fetch` manual em páginas | TanStack Query numa feature |
| Estado global para tudo | Estado perto do uso; URL para filtros |
| Páginas com 500 linhas e regras de negócio | Páginas só compõem |
| Strings de rota espalhadas | `paths.ts` |
| Copiar/colar componentes "quase iguais" | Variantes via CVA |
| Esquecer loading/vazio/erro | 4 estados obrigatórios |
| `<div onClick>` | `<button>` / semântica correta |
| Instalar libs sem critério | ADR + justificação |
| README desatualizado | README atualizado no mesmo commit |
| Pedir "faz a app toda" à IA | Plano → passos pequenos → verificação |

---

## 15. Roteiro de estudo / exercícios (TODO)

Para consolidares, implementa **tu** estes passos (usa a IA como revisora, não como autora):

- [ ] **Ex. 1 — Fundações:** criar projeto com o script §5.2 e preencher `globals.css` com os teus tokens (claro/escuro).
- [ ] **Ex. 2 — Tema:** implementar `theme.ts` + botão de alternância sem *flash* (§4.3).
- [ ] **Ex. 3 — Primitivos:** implementar `Button` com CVA (variantes + `asChild` + `loading`) e escrever 3 testes.
- [ ] **Ex. 4 — AppShell:** layout com Sidebar colapsável e Topbar; testar em 3 larguras.
- [ ] **Ex. 5 — Feature completa:** `features/orders` (API mock → hook → tabela → formulário) com os 4 estados.
- [ ] **Ex. 6 — Documentação:** escrever todos os READMEs com o template §11.1 e o `CLAUDE.md`.
- [ ] **Ex. 7 — Fronteiras:** configurar ESLint para impedir importar "para cima" (§3.4).
- [ ] **Ex. 8 — Nova tela só com IA:** usar o prompt §12.3 e avaliar se a IA respeitou as regras; ajustar `CLAUDE.md` onde falhou.

### Perguntas de autoavaliação

1. Porque é que os componentes usam `bg-primary` e não `bg-blue-600`?
2. Qual a diferença entre estado de servidor, de URL e de UI? Onde vive cada um?
3. Que imports são proibidos entre `components/ui` e `features/`? Porquê?
4. O que deve estar num README de pasta para uma IA perceber como acrescentar algo novo?
5. Quais os 4 estados de qualquer tela?

---

### Resumo em uma linha

> **Briefing → decisões (ADR) → tokens/tema → scaffolding → camadas e pastas → primitivos → features → páginas → qualidade → tudo documentado em README + CLAUDE.md → trabalhar em passos pequenos com a IA, sempre com `pnpm check`.**
