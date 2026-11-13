# FastAPI — Exercícios

## Bloco 1 — Routers
1. Quebra uma API monolítica de exemplo (3 recursos) em 3 routers separados com prefixos e tags.
2. **Aplicado:** revê a organização de routers do PriceGuard — cada recurso do domínio tem o seu próprio router?

## Bloco 2 — Dependencies
1. Cria uma dependency `get_db` com `yield` que garante fechamento da sessão mesmo com exceção.
2. Cria uma dependency que depende de outra dependency (ex: `get_current_user` depende de `get_db`).
3. **Aplicado:** troca a implementação da dependency de repositório do PriceGuard entre uma versão fake (testes) e a real (Postgres) sem alterar nenhum endpoint.

## Bloco 3 — Pydantic
1. Cria `DiscrepanciaCreate` e `DiscrepanciaResponse` como schemas separados da entidade de domínio.
2. Adiciona um `model_validator` que rejeita uma discrepância se preço SAP e preço etiqueta forem iguais (não é discrepância).
3. **Aplicado:** audita os schemas do PriceGuard — algum endpoint está a devolver a entidade de domínio diretamente?

## Bloco 4 — Middleware
1. Escreve um middleware que loga método, path e tempo de resposta de cada request.
2. **Aplicado:** adiciona esse middleware ao PriceGuard e usa-o para identificar o endpoint mais lento.

## Bloco 5 — Authentication
1. Implementa login com JWT do zero (gerar token, dependency que valida, endpoint protegido).
2. Adiciona um nível de autorização (ex: só "gestor" pode resolver uma discrepância).
3. **Aplicado:** define quem no PriceGuard pode criar tasks vs quem só pode visualizar.

## Bloco 6 — WebSocket
1. Implementa um `ConnectionManager` simples com broadcast para todas as conexões ativas.
2. Adiciona Redis pub-sub para o broadcast funcionar com múltiplos workers (não só um processo).
3. **Aplicado:** implementa o WebSocket de notificações do PriceGuard (já está identificado no teu PROCEDIMENTOS.md).

## Bloco 7 — Background Processing
1. Usa `BackgroundTasks` para enviar um "email" fake depois de responder ao cliente.
2. Cria uma task Celery equivalente e compara: o que muda se o processo cair no meio?
3. **Aplicado:** decide e justifica: o parsing do MHTML do PriceGuard deve ser `BackgroundTasks` ou task Celery? Implementa a escolha.
