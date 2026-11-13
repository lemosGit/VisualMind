# Arquitetura — Exercícios

## Bloco 1 — Separation of Concerns
1. Pega um endpoint qualquer (teu ou de exemplo) que mistura validação + query + formatação e separa em 3 funções/camadas distintas.
2. **Aplicado:** encontra 1 endpoint no PriceGuard que viola SoC e refatora.

## Bloco 2 — Dependency Inversion
1. Escreve um `Protocol PriceRepository` no domínio e duas implementações (`InMemory`, `Postgres`) sem que o domínio importe SQLAlchemy.
2. Demonstra trocar a implementação injetada num teste sem alterar o caso de uso.

## Bloco 3 — Repository Pattern
1. Implementa `TaskRepository` com `get`, `save`, `list`, `delete` para uma entidade simples.
2. **Aplicado:** completa a implementação Postgres do `PriceDiscrepancyRepository` do PriceGuard.

## Bloco 4 — Service Layer
1. Cria uma service que orquestra 2 repositórios (ex: cria discrepância + cria task associada) sem lógica de negócio pura dentro dela.
2. **Aplicado:** revê a service layer do PriceGuard — algum use case tem lógica de negócio "vazando" para o router?

## Bloco 5 — Use Cases
1. Modela `DetectarDiscrepancia` como classe com um único método `executar()`, recebendo dependências via construtor.
2. **Aplicado:** lista todos os use cases reais do PriceGuard e confirma que cada um tem nome de negócio, não `create`/`update` genérico.

## Bloco 6 — Domain Model
1. Cria uma entidade de domínio pura (`PriceDiscrepancy`) com uma regra de negócio (ex: "só é discrepância se diferença > X%") testável sem nenhum import de framework.
2. Escreve o teste unitário dessa entidade sem tocar em `pytest`-fixtures de DB.

## Bloco 7 — Dependency Injection
1. Implementa DI manual (sem framework) passando dependências pelo construtor de uma classe.
2. Reescreve o mesmo usando `Depends` do FastAPI e compara as duas abordagens.
3. **Aplicado — fecho da semana:** audita o PriceGuard camada por camada (domain → application → infrastructure) e documenta num `.md` curto toda violação de Dependency Inversion encontrada.
