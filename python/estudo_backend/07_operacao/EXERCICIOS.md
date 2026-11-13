# Operação — Exercícios

## Bloco 1 — Logs
1. Substitui todos os `print()` de um módulo por logging estruturado em JSON com níveis apropriados.
2. Adiciona um request ID que aparece em todos os logs de um mesmo request (via middleware).
3. **Aplicado:** audita os logs atuais do PriceGuard — algum dado sensível (preços internos, credenciais SMB) está a ser logado por engano?

## Bloco 2 — Monitoring
1. Sobe um Prometheus + Grafana local via Docker e expõe uma métrica customizada de uma API simples.
2. **Aplicado:** desenha (mesmo sem implementar tudo) quais 3 métricas de negócio o PriceGuard deveria expor para a gestão do Kero.

## Bloco 3 — Metrics
1. Implementa um contador (nº de imports processados) e um histograma (tempo de parsing) usando `prometheus-client`.
2. **Aplicado:** instrumenta o parser MHTML do PriceGuard com um histograma real de tempo de processamento.

## Bloco 4 — Tracing
1. Simula um trace ID manual que atravessa 2 "serviços" fake (API → task), imprimindo o mesmo ID nos dois.
2. **Aplicado:** garante que o ID de um `ImportBatch` aparece nos logs de todas as etapas do pipeline do PriceGuard (parsing → detecção → task).

## Bloco 5 — Health Checks
1. Implementa `/health/live` (processo vivo) e `/health/ready` (DB e Redis respondem) num FastAPI de exemplo.
2. **Aplicado:** adiciona os dois health checks reais ao PriceGuard e liga-os ao `docker-compose` (`healthcheck:`).

## Bloco 6 — CI/CD
1. Cria um workflow GitHub Actions: lint → pytest → build da imagem Docker, falhando rápido no lint.
2. **Aplicado — fecho do roadmap:** implementa o pipeline CI/CD completo do PriceGuard (lint, testes unit+integration, build, e opcionalmente deploy) e confirma que ele bloqueia merge se os 32+ testes não passarem.
