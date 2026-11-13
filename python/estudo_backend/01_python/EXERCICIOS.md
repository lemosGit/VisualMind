# Python Avançado — Exercícios

## Bloco 1 — Funções
1. Escreve uma função `retry(fn, tentativas=3)` que recebe outra função e a executa até `tentativas` vezes, capturando exceções.
2. Implementa uma closure `criar_contador()` que devolve uma função `incrementar()` mantendo estado sem variáveis globais.
3. **Aplicado:** refatora uma função do PriceGuard que tem mais de 4 parâmetros posicionais para usar keyword-only args.

## Bloco 2 — Classes
1. Cria uma classe `PrecoDiscrepancia` com `@dataclass`, incluindo `__eq__` automático. Testa comparação entre duas instâncias.
2. Implementa duas subclasses de uma ABC `NotificadorBase` (ex: `EmailNotificador`, `SlackNotificador`) seguindo o mesmo padrão do teu `KeyboardInjector`.
3. **Aplicado:** desenha (em código) a interface `PriceDiscrepancyRepository` como ABC antes de implementares o Postgres repository.

## Bloco 3 — Typing
1. Define um `Protocol` `Repository[T]` com métodos `get`, `save`, `list`. Implementa uma classe concreta que o satisfaz sem herdar dele.
2. Usa `TypedDict` para modelar a estrutura de uma linha extraída do MHTML antes de virar entidade.
3. **Aplicado:** roda `mypy` sobre um módulo real do PriceGuard e corrige os 5 primeiros erros de tipo.

## Bloco 4 — Exceptions
1. Cria uma hierarquia: `PriceGuardError` → `ImportError`, `SMBError`, `ValidationError`. Escreve um `try/except` que trata cada uma diferente.
2. Demonstra `raise X from e` e explica no comentário o que muda no traceback vs `raise X` simples.
3. **Aplicado:** adiciona um exception handler global no FastAPI do PriceGuard que converte `SMBError` em HTTP 503 com mensagem clara.

## Bloco 5 — Context Managers
1. Implementa um context manager com `@contextmanager` que mede e imprime o tempo de execução do bloco `with`.
2. Implementa um context manager de "transação fake" que faz commit se não houver exceção e rollback se houver.
3. **Aplicado:** envolve a chamada real ao SMB do PriceGuard num context manager que garante fechamento da conexão mesmo com falha.

## Bloco 6 — Decorators
1. Escreve `@log_execution_time` que loga o tempo de qualquer função decorada, usando `functools.wraps`.
2. Escreve um decorator parametrizado `@retry(vezes=3, delay=1)`.
3. **Aplicado:** aplica o decorator de logging a 2 handlers reais do PriceGuard e verifica os logs gerados.

## Bloco 7 — Generators
1. Escreve um generator `ler_linhas_grandes(path)` que lê um arquivo linha a linha sem carregar tudo em memória.
2. Compara memória/tempo entre uma list comprehension e uma generator expression para 1 milhão de itens (usa `sys.getsizeof`).
3. **Aplicado:** reescreve o parser MHTML do PriceGuard para usar generator na extração de linhas da planilha.

## Bloco 8 — Async/await
1. Escreve duas funções, uma com `time.sleep` dentro de `async def` e outra com `asyncio.sleep`, e demonstra o bloqueio do event loop na primeira.
2. Usa `asyncio.gather` para rodar 3 "chamadas" simuladas de rede em paralelo e mede o ganho de tempo vs sequencial.
3. **Aplicado:** implementa o polling SMB do PriceGuard como task async que não bloqueia o servidor FastAPI enquanto espera novos arquivos.

## Bloco 9 — Packages
1. Cria um pacote instalável mínimo (`pyproject.toml`, `src/meupacote/`) e instala-o localmente com `pip install -e .`.
2. Documenta em texto por que a árvore `domain/application/infrastructure` do PriceGuard é uma escolha de packages, não só de pastas.

## Bloco 10 — Virtual Environments
1. Cria um venv do zero, gera um lockfile reprodutível, e recria o ambiente numa pasta diferente confirmando versões idênticas.
2. **Aplicado:** confirma que o Dockerfile do PriceGuard instala exatamente as versões do lockfile (sem `pip install` solto sem pin).
