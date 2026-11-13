# Banco de Dados — Manual

## 1. SQL
JOINs (inner/left/right), agregações (`GROUP BY`, `HAVING`), subqueries vs CTEs (`WITH`), window functions (`ROW_NUMBER`, `RANK`) — já usaste `DISTINCT ON` no Condomínio Girassol, que é primo disto.

## 2. PostgreSQL
Tipos específicos (`JSONB`, `ARRAY`, `ENUM`), `EXPLAIN ANALYZE` para ler plano de execução, diferença entre PostgreSQL e SQLite (que usaste no events marketplace) em concorrência e tipos.

## 3. Índices
B-tree (padrão), quando um índice ajuda vs quando atrapalha (escrita fica mais lenta), índice composto e ordem das colunas importa, índice único como constraint de negócio.

## 4. Transações
ACID na prática, `BEGIN/COMMIT/ROLLBACK`, níveis de isolamento (read committed é o padrão do Postgres), race conditions que só aparecem sob concorrência real.

## 5. Relacionamentos
1:N, N:N (tabela associativa), `ON DELETE CASCADE` vs `RESTRICT`, quando desnormalizar é uma decisão consciente (não preguiça).

## 6. Migrations
Alembic (já usaste no Condomínio Girassol): migração incremental e reversível, `upgrade`/`downgrade`, por que nunca editar o schema direto em produção.

## 7. SQLAlchemy
ORM vs Core (query builder), `Session` e unit of work, lazy loading vs eager loading (`joinedload`) — causa clássica de N+1 queries, mapear entidade de domínio para modelo de tabela sem acoplar as duas.
