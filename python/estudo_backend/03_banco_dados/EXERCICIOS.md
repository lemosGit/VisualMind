# Banco de Dados — Exercícios

## Bloco 1 — SQL
1. Escreve uma query com `JOIN` + `GROUP BY` que conta discrepâncias por loja.
2. Reescreve a mesma query usando uma CTE (`WITH`) e compara legibilidade.
3. **Aplicado:** escreve a query real que vai alimentar o relatório "discrepâncias por loja por semana" do PriceGuard.

## Bloco 2 — PostgreSQL
1. Cria uma tabela usando `JSONB` para guardar metadados variáveis de um import, e faz uma query filtrando por uma chave do JSON.
2. Roda `EXPLAIN ANALYZE` numa query lenta de propósito (sem índice) e depois com índice — compara o plano.

## Bloco 3 — Índices
1. Cria uma tabela com 100k linhas simuladas, mede tempo de uma busca sem índice vs com índice.
2. Cria um índice composto e demonstra (com `EXPLAIN`) que a ordem das colunas na query importa.
3. **Aplicado:** identifica no PriceGuard qual coluna (ex: `barcode`, `store_id`) mais precisa de índice pelas queries mais frequentes.

## Bloco 4 — Transações
1. Simula uma race condition: dois processos "concorrentes" decrementando o mesmo saldo sem transação — mostra o erro.
2. Corrige com transação + lock (`SELECT FOR UPDATE`) e mostra o resultado correto.
3. **Aplicado:** garante que a criação de uma discrepância + task associada no PriceGuard acontece dentro de uma única transação (tudo ou nada).

## Bloco 5 — Relacionamentos
1. Modela `ImportBatch` 1:N `PriceDiscrepancy` 1:N `Task`, com `ON DELETE CASCADE` onde faz sentido.
2. Modela um N:N (ex: `Task` N:N `Usuario` se uma task puder ter vários responsáveis) com tabela associativa.

## Bloco 6 — Migrations
1. Cria uma migration Alembic do zero para uma tabela nova, roda `upgrade` e depois `downgrade`.
2. Cria uma migration que altera uma coluna existente sem perder dados (ex: renomear + migrar valores).
3. **Aplicado:** cria a migration real para `ImportBatch` no PriceGuard.

## Bloco 7 — SQLAlchemy
1. Reproduz um problema N+1 (loop que faz uma query por item) e corrige com `joinedload`.
2. Implementa um repositório concreto usando `Session` que não vaza `Session` para fora da camada de infraestrutura.
3. **Aplicado:** implementa o Postgres repository do PriceGuard (a próxima entrega real do teu PROCEDIMENTOS.md), mapeando entidade de domínio ↔ modelo SQLAlchemy sem misturar as duas.
