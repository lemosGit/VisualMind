# Infraestrutura — Exercícios

## Bloco 1 — SMB/CIFS
1. Conecta-te via Python (`smbprotocol` ou similar) a um share SMB de teste e lista arquivos.
2. Implementa um polling simples que detecta arquivos novos comparando timestamps entre execuções.
3. **Aplicado:** substitui o client SMB simulado do PriceGuard pelo client real contra um share de teste.

## Bloco 2 — MHTML
1. Abre um `.mht`/`.mhtml` real em Python, extrai as partes MIME, chega até à tabela HTML.
2. Compara o parser sintético atual do PriceGuard com um export real — documenta as diferenças estruturais encontradas.
3. **Aplicado — risco mais alto do teu projeto:** substitui o fixture MHTML sintético por um export real do Hioffice/SAP e corrige o parser para os casos que quebrarem.

## Bloco 3 — Redis
1. Implementa cache simples (get/set com TTL) para uma consulta cara.
2. Implementa pub-sub: um processo publica, outro processo (separado) recebe e imprime.
3. **Aplicado:** usa Redis pub-sub para o broadcast do WebSocket de notificações do PriceGuard funcionar com múltiplos workers Uvicorn.

## Bloco 4 — Celery
1. Cria uma task Celery simples com retry automático em caso de exceção.
2. Demonstra o problema de idempotência: uma task que "soma 1" rodada duas vezes por engano — corrige para ser idempotente.
3. **Aplicado:** transforma o parsing do MHTML do PriceGuard numa task Celery com retry e idempotência (não duplica discrepâncias se rodar 2x sobre o mesmo import).

## Bloco 5 — Docker
1. Escreve um `Dockerfile` multi-stage para uma app Python simples.
2. Escreve um `docker-compose.yml` com API + Postgres + Redis + worker Celery, com healthchecks entre serviços.
3. **Aplicado:** revê o `docker-compose` do PriceGuard — todos os serviços têm healthcheck e dependem corretamente uns dos outros (`depends_on: condition: service_healthy`)?
