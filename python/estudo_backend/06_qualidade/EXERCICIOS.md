# Qualidade — Exercícios

## Bloco 1 — pytest
1. Escreve 5 testes para uma função de validação de preço usando `@pytest.mark.parametrize` para cobrir casos-limite.
2. **Aplicado:** identifica no PriceGuard uma função testada com múltiplos `def test_x1`, `def test_x2` repetitivos e converte para parametrizado.

## Bloco 2 — Unit tests
1. Escreve testes unitários puros para a entidade de domínio `PriceDiscrepancy` (regra de negócio), sem tocar em DB nem framework.
2. Mede quanto tempo demora rodar 50 testes unitários vs 5 testes de integração — confirma a diferença de velocidade na prática.

## Bloco 3 — Integration tests
1. Escreve um teste de integração real contra um Postgres de teste (container Docker dedicado a testes), criando e lendo uma linha.
2. **Aplicado:** escreve o primeiro teste de integração real do PriceGuard contra o Postgres repository (não mais só in-memory).

## Bloco 4 — Mocks
1. Usa `unittest.mock.patch` para simular uma falha de conexão SMB e testa se o sistema trata o erro corretamente.
2. Demonstra o risco de mock excessivo: um teste que passa com mock mas falharia com a implementação real (cria o exemplo de propósito).
3. **Aplicado:** revê os 32 testes atuais do PriceGuard — quantos usam mock do SMB/DB e quantos testam a coisa real?

## Bloco 5 — Fixtures
1. Cria uma fixture `db_session` com escopo `function` que cria e limpa uma transação de teste a cada teste.
2. Cria uma fixture composta: `discrepancia_exemplo` que depende de `db_session`.
3. **Aplicado:** organiza as fixtures do PriceGuard em `conftest.py` por camada (domain, application, infrastructure).

## Bloco 6 — Coverage
1. Roda `pytest --cov` num projeto pequeno, identifica uma linha nunca executada e escreve o teste que falta.
2. **Aplicado — fecho da semana:** gera o relatório de coverage do PriceGuard, identifica os 3 módulos mais fracos e escreve pelo menos 1 teste de integração real para cada.
