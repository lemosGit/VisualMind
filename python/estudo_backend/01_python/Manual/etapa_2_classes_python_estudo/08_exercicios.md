# 08 — Exercícios da Etapa 2

## Regras

Não consultar soluções durante a primeira tentativa.

Para cada exercício:

1. compreender o problema;
2. escrever uma solução mínima;
3. testar;
4. refatorar;
5. explicar por escrito por que escolheste aquela abordagem.

---

# Nível 1 — Classes

## Exercício 1 — Book

Cria `Book` com:

- `title`;
- `author`;
- `pages`;
- `is_long()`.

Regra:

```text
300 páginas ou mais → True
menos de 300 → False
```

## Exercício 2 — BankAccount

Cria:

```text
balance
deposit()
withdraw()
```

Regras:

- depósito não pode ser negativo;
- levantamento não pode exceder o saldo.

## Exercício 3 — Product

Cria um produto com:

- nome;
- preço;
- quantidade.

Adiciona:

```text
total_price()
```

---

# Nível 2 — Tipos de métodos

## Exercício 4 — Temperature

Implementa:

```text
to_fahrenheit()
from_fahrenheit()
is_valid()
```

Usa corretamente:

- método de instância;
- `classmethod`;
- `staticmethod`.

Depois justifica cada escolha.

## Exercício 5 — User Factory

Cria:

```text
User
    name
    email
```

Implementa:

```text
User.guest()
User.from_email(...)
```

Os dois devem ser construtores alternativos.

---

# Nível 3 — `__init__` e `__new__`

## Exercício 6 — PositiveNumber

Cria uma subclasse de `int`.

Requisitos:

- valores negativos devem gerar `ValueError`;
- a validação deve acontecer em `__new__`.

Depois explica por que `__init__` não é a melhor ferramenta para esse caso.

---

# Nível 4 — Dataclasses

## Exercício 7 — Product Dataclass

Cria `Product` usando `@dataclass`.

Inclui:

- `name`;
- `price`;
- `quantity`;
- `total_price()`.

Testa dois produtos iguais.

## Exercício 8 — Cart

Cria:

```text
Cart
    items
```

Usa `field(default_factory=list)`.

Adiciona:

```text
add_product()
total()
```

Verifica que dois carts diferentes não compartilham a mesma lista.

---

# Nível 5 — Debugging e testes

## Exercício 9 — `__repr__`

Cria uma classe com uma representação útil para debugging.

A representação não deve conter informações secretas.

## Exercício 10 — `__eq__`

Cria uma entidade que considera dois objetos iguais quando possuem o mesmo identificador.

Testa:

- mesmo identificador;
- identificadores diferentes;
- outro tipo.

---

# Nível 6 — Herança

## Exercício 11 — Notifications

Cria:

```text
Notification
    send()

EmailNotification
    send()

SmsNotification
    send()
```

Usa uma abstração adequada.

---

# Nível 7 — Composição

## Exercício 12 — Printer

Cria:

```text
Printer
    print()
```

Depois cria:

```text
ReportService
```

O serviço deve receber uma impressora por composição.

Não herdes `ReportService` de `Printer`.

---

# Nível 8 — Strategy

## Exercício 13 — KeyboardInjector

Cria:

```text
KeyboardInjector
LinuxInjector
WindowsInjector
FakeInjector
BarcodeService
```

O `BarcodeService` deve receber a estratégia.

Testa com `FakeInjector`.

---

# Nível 9 — Integração

## Exercício 14 — Barcode Bridge

Simula um sistema:

```text
BarcodeService
       |
       v
KeyboardInjector
       |
   ┌───┴────┐
   v        v
 Linux    Windows
```

O serviço recebe um código de barras e solicita ao injector que o envie.

Não coloques lógica de Linux ou Windows dentro do serviço.

---

# Desafio final

Cria uma pequena aplicação em que:

1. existe uma entidade `Product`;
2. existe um serviço `BarcodeService`;
3. existe uma abstração `KeyboardInjector`;
4. existem pelo menos duas implementações;
5. existe uma implementação fake para testes;
6. `Product` usa `dataclass`;
7. os objetos possuem `repr` útil;
8. os testes verificam igualdade;
9. a seleção da estratégia acontece fora do serviço;
10. o serviço não conhece detalhes do sistema operacional.

## Critério de aprovação

Consegues explicar:

```text
Por que Product é dataclass?
Por que KeyboardInjector é abstração?
Por que LinuxInjector não deve estar dentro de BarcodeService?
Por que FakeInjector existe?
Quando usarias classmethod?
Quando usarias staticmethod?
Qual a diferença entre __new__ e __init__?
Por que composição pode ser melhor que herança?
```

Se não conseguires responder sem consultar o material, a etapa ainda não está consolidada.
