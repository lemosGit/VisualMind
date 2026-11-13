# Python Avançado — Manual

## 1. Funções
O que importa não é a sintaxe, é entender: funções são objetos de primeira classe (podes passá-las, retorná-las, guardá-las em listas), `*args`/`**kwargs` para assinaturas flexíveis, closures (função que "lembra" variáveis do escopo onde nasceu), e a diferença entre argumentos posicionais/nomeados/keyword-only (`def f(a, *, b)`).
Onde já usas isto: nos teus injectors (`factory.py` do Barcode Bridge) e nas dependencies do FastAPI.

## 2. Classes
Além de atributos/métodos: `@classmethod` vs `@staticmethod` vs método de instância, `__init__` vs `__new__`, dataclasses (`@dataclass`) para reduzir boilerplate, `__repr__`/`__eq__` para debugging e testes, herança vs composição (composição geralmente ganha em Clean Architecture).
Onde já usas: `KeyboardInjector` (ABC) → `LinuxInjector`/`WindowsInjector` é herança com Strategy Pattern — o teu próprio código já ensina isto.

## 3. Typing
`typing` não é decoração — é contrato. `Optional[X]` = `X | None`, `Union`, `list[X]` genérico, `Protocol` para duck typing tipado (interfaces sem herança), `TypedDict` para dicts com forma fixa, `Generic[T]` para classes parametrizadas. Pydantic (que já usas) é construído em cima disto.
Aplicação real: tipar corretamente os repositórios do PriceGuard antes de implementar o Postgres repository — o `Protocol` da interface deve já existir antes da implementação concreta (Dependency Inversion).

## 4. Exceptions
Hierarquia de exceções custom (`class PriceGuardError(Exception)` → `class SMBConnectionError(PriceGuardError)`), `try/except/else/finally`, re-raise com `raise ... from e` (preserva o traceback original), quando NÃO capturar (não engolir exceptions silenciosamente). Em FastAPI: exception handlers globais (`@app.exception_handler`).
Aplicação real: o parser MHTML do PriceGuard precisa de uma hierarquia de exceções própria para distinguir "arquivo corrompido" de "SMB indisponível" de "formato inesperado".

## 5. Context Managers
`with` não é só para arquivos. `__enter__`/`__exit__`, `contextlib.contextmanager` (a forma rápida com `yield`), por que servem para garantir cleanup (conexões DB, locks, transações) mesmo com exceção no meio.
Aplicação real: uma transação SQLAlchemy deveria ser um context manager — commit no sucesso, rollback automático na exceção.

## 6. Decorators
Função que recebe função, devolve função. `@wraps` (preserva metadata), decorators com argumentos (`@retry(times=3)`), decorators de classe. FastAPI usa isto para rotas (`@router.get(...)`) e Celery para tasks (`@app.task`).
Aplicação real: um decorator `@log_execution_time` para instrumentar os handlers de detecção de discrepância de preço.

## 7. Generators
`yield` pausa e retoma execução, mantendo estado — memória constante mesmo para grandes volumes. Generator expressions vs list comprehensions. `yield from`. Essencial ao processar arquivos MHTML grandes linha a linha sem carregar tudo em memória.
Aplicação real: o parser do MHTML deveria iterar linha a linha via generator, não carregar o Excel inteiro de uma vez.

## 8. Async/await
Concorrência cooperativa (não paralelismo real em CPU). `async def`, `await`, event loop, por que bloquear com código síncrono dentro de `async def` trava tudo (`time.sleep` vs `asyncio.sleep`). `asyncio.gather` para paralelizar I/O. FastAPI é async-first; SMB polling e WebSocket dependem disto.
Aplicação real: o WebSocket de notificações do PriceGuard e o polling SMB devem correr em tasks async separadas sem bloquear o loop principal.

## 9. Packages
Diferença entre módulo e pacote (`__init__.py`), imports absolutos vs relativos, `pyproject.toml` vs `setup.py`, publicar/estruturar um pacote instalável, layout `src/`.
Aplicação real: a estrutura Clean Architecture do PriceGuard (domain/application/infrastructure) já é organização em packages — vale mapear o porquê de cada `__init__.py` existir.

## 10. Virtual Environments
Isolamento de dependências por projeto. `venv`, `pip freeze` vs lockfiles reais (`pip-tools`, `poetry`, `uv`), por que nunca instalar globalmente, reprodutibilidade (a mesma disciplina de versões exatas que já aplicas em `package.json`).
Aplicação real: garantir que o `requirements.txt`/lockfile do PriceGuard reflete exatamente o que está no Docker.
