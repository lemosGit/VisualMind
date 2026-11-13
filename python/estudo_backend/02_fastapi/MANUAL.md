# FastAPI — Manual

## 1. Routers
`APIRouter` separa endpoints por domínio (`/discrepancies`, `/tasks`) e evita um `main.py` gigante. `prefix`, `tags`, `include_router`. Isto é literalmente organização por Use Case — conecta direto com a semana de Arquitetura.

## 2. Dependencies
`Depends()` é injeção de dependência nativa do framework — não é "mais uma feature", é o mecanismo que te permite trocar um repositório fake por um real sem tocar nos endpoints. Dependencies encadeadas, `yield` em dependency para cleanup (ex: fechar sessão DB), `Depends` para autenticação.

## 3. Pydantic
Validação declarativa de dados na fronteira do sistema. `BaseModel`, `Field` com validações, `model_validator` para regras entre campos, schemas de entrada (`Create`) vs saída (`Response`) — nunca expor a entidade de domínio direto na API.

## 4. Middleware
Código que roda em todo request/response (logging, CORS, timing, tratamento de exceção). `@app.middleware("http")`. Diferença entre middleware e dependency: middleware não sabe de rotas específicas, roda sempre.

## 5. Authentication
JWT (já usaste no Condomínio Girassol e no TaxiPay): geração de token, verificação via dependency, `OAuth2PasswordBearer`. Separar autenticação (quem és) de autorização (o que podes fazer).

## 6. WebSocket
Conexão persistente bidirecional. `@app.websocket`, `WebSocketDisconnect`, gerenciar múltiplas conexões (`ConnectionManager` — já implementaste isto no Condomínio Girassol). Broadcast via Redis pub-sub quando há múltiplos workers.

## 7. Background Processing
`BackgroundTasks` do FastAPI (para tarefas curtas pós-resposta) vs Celery (para tarefas pesadas/assíncronas de verdade, com retry e fila). Saber quando cada um se aplica é decisão de arquitetura, não só de sintaxe.
