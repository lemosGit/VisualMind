# Operação — Manual

## 1. Logs
Logging estruturado (JSON, não `print`), níveis (`DEBUG/INFO/WARNING/ERROR`), correlação de logs entre requests (request ID), o que NUNCA logar (dados sensíveis).

## 2. Monitoring
Observar o estado do sistema em tempo real — diferente de logs (eventos discretos) porque foca em séries temporais e alertas. Ex: Prometheus + Grafana.

## 3. Metrics
Números agregados ao longo do tempo: contadores (nº de discrepâncias detectadas), gauges (conexões ativas), histogramas (latência de requests). Métricas de negócio (não só técnicas) são o que dá valor real ao PriceGuard perante gestão.

## 4. Tracing
Rastrear uma requisição através de múltiplos serviços/camadas (distributed tracing). Um trace ID que atravessa API → Celery task → DB, permitindo ver onde o tempo foi gasto.

## 5. Health Checks
Endpoint que confirma se o serviço (e as suas dependências — DB, Redis, SMB) está operacional. Diferença entre "liveness" (o processo está vivo) e "readiness" (está pronto para receber tráfego) — importante em Docker/orquestração.

## 6. CI/CD
Pipeline automático: lint → testes → build → deploy. Falha rápida (fail fast) nos passos baratos antes dos caros. Já tens governança GitHub definida noutro projeto — falta ligar isso a um pipeline real de testes+deploy do PriceGuard.
