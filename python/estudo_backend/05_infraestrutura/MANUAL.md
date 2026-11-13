# Infraestrutura — Manual

## 1. SMB/CIFS
Protocolo de compartilhamento de arquivos Windows. Autenticação, montagem/leitura remota, polling (verificar periodicamente por arquivos novos) vs eventos — o PriceGuard usa polling porque SMB não tem notificação nativa de mudança confiável.

## 2. MHTML
Formato "web page, single file" que o Excel/Hioffice exporta — na prática HTML+CSS+recursos encapsulados num único arquivo MIME. Parsing é diferente de um `.xlsx` real: precisas de um parser MIME antes de chegar ao HTML/tabela.

## 3. Redis
Estrutura de dados em memória. Usos no teu contexto: cache, fila (com Celery), pub-sub (broadcast de WebSocket entre workers), locks distribuídos (evitar processar o mesmo import duas vezes).

## 4. Celery
Fila de tasks assíncronas com workers separados do processo web. Broker (Redis), task, retry automático, idempotência (uma task pode rodar mais de uma vez — precisa ser segura para isso).

## 5. Docker
Isolamento de ambiente via containers. `Dockerfile` (build da imagem), `docker-compose` (orquestrar múltiplos serviços: API, Postgres, Redis, worker Celery), volumes para persistência, networks para comunicação entre containers.
