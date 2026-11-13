# Qualidade — Manual

## 1. pytest
Runner e framework de testes. `assert` puro, descoberta automática de testes, parametrização (`@pytest.mark.parametrize` para não repetir teste com dados diferentes), marks customizados.

## 2. Unit tests
Testam uma unidade isolada (função, classe) sem I/O real. Rápidos, muitos, primeira linha de defesa. Domain model puro (sem framework) é o mais fácil de testar em unit.

## 3. Integration tests
Testam a integração real entre componentes (DB real, ainda que de teste; SMB real ou simulado fielmente). Mais lentos, menos numerosos, pegam o que unit tests não pegam (queries erradas, config errada).

## 4. Mocks
Substituem uma dependência real por uma falsa e controlada, para isolar o que está a ser testado. `unittest.mock.Mock`/`patch`, `pytest-mock`. Cuidado: mock demais esconde bugs reais de integração.

## 5. Fixtures
Setup/teardown reutilizável em pytest (`@pytest.fixture`). Escopo (`function`, `module`, `session`), fixtures compostas (uma fixture usa outra). Já é o mecanismo que sustenta os 32 testes do PriceGuard.

## 6. Coverage
Percentagem de código executado pelos testes (`pytest-cov`). Métrica útil mas não é objetivo em si — 100% de cobertura com asserts fracos não vale nada. Serve para achar código nunca testado, não para perseguir número.
