# Arquitetura — Manual

## 1. Separation of Concerns
Cada parte do código tem uma única razão para existir/mudar. Sintoma de violação: um endpoint FastAPI que valida, consulta DB e formata resposta de negócio tudo junto.

## 2. Dependency Inversion
Módulos de alto nível não dependem de módulos de baixo nível — ambos dependem de abstrações. Na prática: o domínio define uma interface (`Protocol`/ABC) de repositório; a infraestrutura implementa. O domínio nunca importa SQLAlchemy.

## 3. Repository Pattern
Abstrai acesso a dados atrás de uma interface (`get`, `save`, `list`). O caso de uso não sabe se os dados vêm de Postgres, memória ou SMB. Já tens a interface desenhada no PriceGuard — falta a implementação Postgres real.

## 4. Service Layer
Camada que orquestra casos de uso, coordenando repositórios/domínio, sem lógica de negócio pura (essa fica no domínio) nem detalhes HTTP (esses ficam no router).

## 5. Use Cases
Uma classe/função por ação de negócio (`DetectarDiscrepancia`, `CriarTask`). Nome do use case = nome do que o negócio realmente faz, não CRUD genérico.

## 6. Domain Model
Entidades e regras de negócio puras, sem dependência de framework nenhum (nem FastAPI, nem SQLAlchemy). Se conseguires testar o domínio sem importar `fastapi`, está correto.

## 7. Dependency Injection
Mecanismo (manual ou via `Depends`) que fornece as dependências de fora para dentro, em vez da classe criar as próprias dependências. Permite trocar implementações (real vs fake) sem tocar no código que as usa.
