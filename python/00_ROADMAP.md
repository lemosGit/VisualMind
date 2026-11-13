# Roadmap — Backend Engineering Profundo (8 semanas)

Baseado no que já tens em produção (Kero PriceGuard, Barcode Bridge, Candongueiro Pay).
Regra: cada conceito estudado é aplicado no mesmo dia, de preferência dentro do PriceGuard real — não em projetos-brinquedo isolados.

Formato diário sugerido: 45min manual + 90-120min exercícios/aplicação. Ajusta à tua rotina.

## Semana 1 — Python avançado (parte 1)
`01_python/MANUAL.md` — funções, classes, typing
`01_python/EXERCICIOS.md` — blocos 1 a 3

## Semana 2 — Python avançado (parte 2)
`01_python/MANUAL.md` — exceptions, context managers, decorators, generators, async/await
`01_python/EXERCICIOS.md` — blocos 4 a 8
Fecho: refatora um módulo real do PriceGuard aplicando pelo menos 4 destes conceitos.

## Semana 3 — FastAPI
`02_fastapi/MANUAL.md` + `EXERCICIOS.md`
routers, dependencies, Pydantic, middleware, authentication, WebSocket, background processing
Fecho: adiciona WebSocket de notificações ao PriceGuard (já está no teu PROCEDIMENTOS.md — usa como entrega real).

## Semana 4 — Banco de dados
`03_banco_dados/MANUAL.md` + `EXERCICIOS.md`
SQL, PostgreSQL, índices, transações, relacionamentos, migrations, SQLAlchemy
Fecho: implementa o Postgres repository + ImportBatch entity que falta no PriceGuard.

## Semana 5 — Arquitetura
`04_arquitetura/MANUAL.md` + `EXERCICIOS.md`
SoC, Dependency Inversion, Repository Pattern, Service Layer, Use Cases, Domain Model, DI
Fecho: audita a Clean Architecture do PriceGuard camada por camada, documenta violações encontradas.

## Semana 6 — Infraestrutura
`05_infraestrutura/MANUAL.md` + `EXERCICIOS.md`
SMB/CIFS, MHTML, Redis, Celery, Docker
Fecho: troca o fixture MHTML sintético por um export real (o risco mais alto identificado no teu projeto).

## Semana 7 — Qualidade
`06_qualidade/MANUAL.md` + `EXERCICIOS.md`
pytest, unit/integration tests, mocks, fixtures, coverage
Fecho: sobe a suite do PriceGuard de 32 testes cobrindo unit para incluir testes de integração reais (Postgres + SMB).

## Semana 8 — Operação + integração final
`07_operacao/MANUAL.md` + `EXERCICIOS.md`
logs, monitoring, metrics, tracing, health checks, CI/CD
Fecho: pipeline CI/CD completo do PriceGuard com health checks e métricas expostas.

## Se só tiveres 1 mês
Comprime assim: Semanas 1-2 → 4 dias (Python já é força tua). Depois segue 1 semana por bloco (FastAPI, DB, Arquitetura, Infra) e junta Qualidade+Operação numa semana final, aplicando tudo direto no PriceGuard sem exercícios isolados.

## Critério de "dominado" por bloco
Não é teres lido o manual — é conseguires explicar o conceito sem notas e apontar onde ele já vive (ou devia viver) no teu código atual.
