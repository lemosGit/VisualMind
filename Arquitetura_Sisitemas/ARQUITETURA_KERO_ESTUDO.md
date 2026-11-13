# Kero App — Guia de Arquitetura Backend e Plano de Aprendizagem

> Projeto-laboratório para aprender arquitetura de software, Python backend e desenvolvimento de sistemas de maior escala.

## 1. Arquitetura

```text
Presentation
    |
    v
Application
    |
    v
Domain
    ^
    |
Infrastructure
```

### Presentation

Responsável pela entrada e saída:

- FastAPI routers
- Pydantic schemas
- WebSocket endpoints
- autenticação HTTP
- serialização
- status codes

Regra mental:

> Como o sistema recebe e devolve informação?

Não deve conter regras de negócio, SQL complexo ou processamento MHTML.

### Application

Representa os casos de uso:

- Importar ficheiro
- Consultar produto
- Detectar diferença
- Confirmar discrepância
- Criar tarefa
- Atribuir tarefa
- Concluir tarefa
- Criar alerta
- Notificar utilizador

Exemplos:

```text
ImportPriceFileService
DetectPriceDifferenceService
CreateTaskService
ResolveDiscrepancyService
NotifyUserService
```

Regra mental:

> O que o sistema precisa fazer?

### Domain

Contém o conhecimento e as regras do negócio.

Entidades do Kero:

```text
Product
PriceSnapshot
PriceDiscrepancy
Task
Alert
```

Exemplo:

```text
Preço anterior = 10.000 Kz
Preço novo     = 12.000 Kz

12.000 > 10.000
tipo = subida
diferença = 2.000 Kz
```

Essas regras não devem depender de FastAPI, PostgreSQL, Redis, React Native ou SMB.

Regra mental:

> Quais são as regras do negócio?

### Infrastructure

Comunica com o mundo externo:

```text
SMBClient
MHTMLParser
PostgresRepository
RedisCache
FCMPushSender
CeleryTasks
```

Exemplos:

- SMB → Windows e partilhas de rede
- MHTMLParser → ficheiros MHTML
- PostgreSQL Repository → persistência
- Redis → cache/estado temporário
- Celery → jobs e processamento assíncrono
- FCM → notificações

Regra mental:

> Como o sistema conversa com o mundo externo?

---

## 2. Dependency Inversion

Evitar:

```text
Application
     |
     v
PostgreSQL
```

Preferir:

```text
Application
     |
     v
Repository Interface
     ^
     |
     +---- PostgreSQL
     |
     +---- SQLite
```

A Application conhece o contrato. A Infrastructure fornece a implementação.

Exemplo:

```text
ProductRepository
       ^
       |
PostgresProductRepository
```

Isso reduz o acoplamento e facilita testes e substituição de tecnologias.

---

## 3. Fluxo do Kero App

```text
SAP
 |
 v
Hioffice
 |
 v
Ficheiro MHTML
 |
 v
SMB / Rede interna
 |
 v
File Watcher
 |
 v
Import Service
 |
 v
Product
 |
 v
PriceSnapshot
 |
 v
Comparação
 |
 v
PriceDiscrepancy
 |
 +---------> Alert
 |
 +---------> Task
 |
 v
React Native
 |
 v
Scanner
 |
 v
Confirmação
 |
 v
Resolução
```

---

## 4. Importação automática

```text
Ficheiro
   |
   v
Watcher
   |
   v
SHA-256
   |
   v
Hash já processado?
   /       \
 sim       não
  |          |
ignorar   processar
             |
             v
         ImportBatch
             |
             v
         Ler MHTML
             |
             v
       Validar produtos
             |
             v
        Comparar preço
             |
       +-----+-----+
       |           |
     igual     diferente
                   |
                   v
          PriceDiscrepancy
              /       \
           Alert      Task
```

### Idempotência

Guardar o hash do ficheiro em:

```text
ImportBatch.ficheiro_hash
```

O mesmo ficheiro não deve ser processado duas vezes.

---

## 5. Onde aplicar esta arquitetura?

É indicada quando existem vários destes fatores:

```text
☑ regras de negócio complexas
☑ banco de dados
☑ APIs externas
☑ autenticação
☑ processamento assíncrono
☑ múltiplos utilizadores
☑ necessidade de testes
☑ crescimento previsto
☑ manutenção longa
☑ equipa de desenvolvimento
```

### E-commerce

```text
Product
Order
Cart
Payment
Customer
Shipment
```

### Bancário

```text
Account
Transaction
Customer
Loan
Payment
```

### Hospitalar

```text
Patient
Appointment
Doctor
Prescription
MedicalRecord
```

### Logística

```text
Shipment
Vehicle
Driver
Warehouse
Delivery
```

### Pagamentos

```text
Payment
Transaction
Customer
Merchant
Terminal
```

### SaaS

```text
Organization
User
Subscription
Invoice
Payment
```

---

## 6. Quando não utilizar?

Para scripts pequenos, não é necessário criar uma arquitetura enorme.

Exemplo:

```text
converter_csv.py
```

Pode simplesmente ser:

```text
CSV
 |
 v
Python
 |
 v
Resultado
```

Criar Presentation, Application, Domain, Infrastructure, repositories e services para um script pequeno seria excesso de engenharia.

---

## 7. Kero como projeto-laboratório

Uma sequência recomendada:

```text
Python
   |
   v
FastAPI
   |
   v
Pydantic
   |
   v
SQLAlchemy
   |
   v
PostgreSQL
   |
   v
Repository Pattern
   |
   v
Service Layer
   |
   v
Domain
   |
   v
Dependency Injection
   |
   v
Authentication
   |
   v
Background Jobs
   |
   v
Redis
   |
   v
Celery
   |
   v
WebSocket
   |
   v
Docker
   |
   v
Testing
   |
   v
Observability
```

Cada tecnologia deve entrar para resolver um problema real.

---

## 8. Aprender por problemas

Não:

```text
"Hoje vou estudar Redis."
```

Preferir:

```text
Problema
   |
   v
Por que preciso de Redis?
   |
   v
Estudo
   |
   v
Implementação
   |
   v
Teste
   |
   v
Medição
   |
   v
Trade-off
```

### Exemplo: Redis

Se muitos funcionários consultarem o mesmo produto:

```text
GET product
      |
      v
    Redis
    /   \
  hit   miss
   |      |
   |      v
   |  PostgreSQL
   |      |
   |      v
   |    Redis
   |
   v
Resposta
```

### Exemplo: Celery

Se uma importação tiver 100.000 produtos:

```text
API
 |
 v
Criar Job
 |
 v
Queue
 |
 v
Worker
 |
 v
Processar
```

### Exemplo: WebSocket

Para alertas em tempo real:

```text
Backend
   |
   | WebSocket
   v
Aplicativo
```

---

## 9. Não adicionar tecnologias sem necessidade

Não começar simplesmente com:

```text
FastAPI
PostgreSQL
Redis
Celery
RabbitMQ
Kafka
Kubernetes
WebSocket
Prometheus
Grafana
```

A pergunta correta é:

> Qual problema esta tecnologia resolve no meu sistema?

Essa mentalidade é mais importante que decorar frameworks.

---

## 10. Evolução recomendada

### Nível 1 — Backend fundamental

```text
Python
FastAPI
Pydantic
SQLAlchemy
PostgreSQL
Alembic
```

Estudar:

- HTTP
- REST
- SQL
- ORM
- migrations
- schemas
- dependency injection

### Nível 2 — Arquitetura

```text
Presentation
Application
Domain
Infrastructure
```

Estudar:

- Separation of Concerns
- Dependency Inversion
- Repository Pattern
- Service Layer
- Use Cases
- Domain Model

### Nível 3 — Importação

```text
SMB
File Watcher
MHTML Parser
ImportBatch
SHA-256
Idempotência
```

### Nível 4 — Processamento assíncrono

Quando necessário:

```text
Redis
Celery
```

### Nível 5 — Tempo real

```text
WebSocket
```

### Nível 6 — Segurança

```text
JWT
RBAC
Password Hashing
Permissions
Audit Logs
```

### Nível 7 — Qualidade

```text
pytest
unit tests
integration tests
mocks
fixtures
coverage
```

Um objetivo importante:

```text
Domain
   |
   +-- testes
```

sem depender de FastAPI, PostgreSQL, Redis ou SMB.

---

## 11. Até onde pode evoluir?

Uma arquitetura madura pode chegar a:

```text
                    Load Balancer
                          |
                    API Gateway
                          |
              +-----------+-----------+
              |                       |
           FastAPI                 WebSocket
              |                       |
              +-----------+-----------+
                          |
                    Application
                          |
                       Domain
                          |
                    Interfaces
                          |
             +------------+------------+
             |            |            |
         PostgreSQL     Redis         Queue
             |                         |
             |                       Workers
             |                         |
             +------------+------------+
                          |
                    Infrastructure
                          |
                +---------+---------+
                |         |         |
               SMB      FCM      External APIs
```

Posteriormente:

```text
Docker
Kubernetes
Prometheus
Grafana
OpenTelemetry
CI/CD
Message Brokers
Event-driven Architecture
Microservices
```

Mas apenas quando houver necessidade.

---

## 12. Mentalidade para carreira Python

Conhecer:

```text
Python + FastAPI + PostgreSQL + Docker + Redis + Celery
```

não é suficiente.

Um backend developer forte entende:

```text
Problema
   |
   v
Requisitos
   |
   v
Modelo
   |
   v
Arquitetura
   |
   v
Regras de negócio
   |
   v
Persistência
   |
   v
Concorrência
   |
   v
Segurança
   |
   v
Performance
   |
   v
Testing
   |
   v
Observabilidade
```

As tecnologias são ferramentas para implementar decisões.

---

## 13. Checklist de estudo

### Python

- [ ] funções
- [ ] classes
- [ ] typing
- [ ] exceptions
- [ ] context managers
- [ ] decorators
- [ ] generators
- [ ] async/await
- [ ] packages
- [ ] virtual environments

### FastAPI

- [ ] routers
- [ ] dependencies
- [ ] Pydantic
- [ ] middleware
- [ ] authentication
- [ ] WebSocket
- [ ] background processing

### Banco de dados

- [ ] SQL
- [ ] PostgreSQL
- [ ] índices
- [ ] transações
- [ ] relacionamentos
- [ ] migrations
- [ ] SQLAlchemy

### Arquitetura

- [ ] Separation of Concerns
- [ ] Dependency Inversion
- [ ] Repository Pattern
- [ ] Service Layer
- [ ] Use Cases
- [ ] Domain Model
- [ ] Dependency Injection

### Infraestrutura

- [ ] SMB/CIFS
- [ ] MHTML
- [ ] Redis
- [ ] Celery
- [ ] Docker

### Qualidade

- [ ] pytest
- [ ] unit tests
- [ ] integration tests
- [ ] mocks
- [ ] fixtures
- [ ] coverage

### Operação

- [ ] logs
- [ ] monitoring
- [ ] metrics
- [ ] tracing
- [ ] health checks
- [ ] CI/CD

---

## 14. Princípio final

Não tente construir imediatamente uma arquitetura gigantesca.

```text
pequeno
   |
   v
entender
   |
   v
testar
   |
   v
identificar problema
   |
   v
evoluir
```

O objetivo não é dizer:

> "Meu projeto utiliza Clean Architecture."

O objetivo é conseguir explicar:

> Por que cada camada existe, qual problema resolve, qual dependência possui,
> qual alternativa poderia ser utilizada e qual custo essa decisão introduz.

Esse conhecimento será transferível para outros projetos Python.

---

# 15. Como transformar Markdown em material para impressão

O Markdown é excelente para escrever, versionar no Git e estudar, mas para impressão o **PDF** normalmente é melhor.

Fluxo recomendado:

```text
Markdown
   |
   v
Pandoc
   |
   v
PDF
   |
   v
Impressão
```

## 15.1 Instalar Pandoc no Ubuntu

```bash
sudo apt update
sudo apt install pandoc
```

Verificar:

```bash
pandoc --version
```

## 15.2 Gerar PDF

```bash
pandoc ARQUITETURA_KERO_ESTUDO.md     -o ARQUITETURA_KERO_ESTUDO.pdf
```

## 15.3 PDF com melhor formatação

Instalar XeLaTeX:

```bash
sudo apt install texlive-xetex
```

Depois:

```bash
pandoc ARQUITETURA_KERO_ESTUDO.md     -o ARQUITETURA_KERO_ESTUDO.pdf     --pdf-engine=xelatex     --toc     -V geometry:margin=2.5cm
```

O `--toc` cria um índice.

O `geometry` define margens adequadas para impressão.

---

# 16. Como estudar com o documento impresso

Não recomendo apenas ler.

Para cada conceito, responde:

```text
1. O que é?
2. Que problema resolve?
3. Por que existe?
4. Quando devo utilizar?
5. Quando não devo utilizar?
6. Como aplico no Kero?
7. Quais são as alternativas?
8. Quais são os trade-offs?
```

Depois:

```text
Conceito
   |
   v
Entender
   |
   v
Implementar no Kero
   |
   v
Testar
   |
   v
Medir
   |
   v
Anotar conclusão
```

---

# 17. Organização física do material

Uma boa estrutura para impressão:

```text
KERO APP — CADERNO DE ARQUITETURA

01 — Python Backend
02 — FastAPI
03 — PostgreSQL
04 — SQLAlchemy
05 — Arquitetura
06 — Domain
07 — Application
08 — Infrastructure
09 — MHTML
10 — SMB
11 — Redis
12 — Celery
13 — WebSocket
14 — Segurança
15 — Testing
16 — Docker
17 — Observabilidade
18 — Performance
19 — System Design
```

Assim podes adicionar novos módulos à medida que o projeto evolui.

---

# 18. Resumo para revisão rápida

```text
Presentation  = Como entro/saio?
Application   = O que o sistema precisa fazer?
Domain        = Quais são as regras?
Infrastructure = Como converso com o mundo externo?
```

E:

```text
Problema
   ↓
Conceito
   ↓
Tecnologia
   ↓
Implementação
   ↓
Teste
   ↓
Medição
   ↓
Trade-off
```

### Princípio arquitetural

```text
Frameworks e infraestrutura podem mudar.

As regras do negócio devem permanecer estáveis.
```
