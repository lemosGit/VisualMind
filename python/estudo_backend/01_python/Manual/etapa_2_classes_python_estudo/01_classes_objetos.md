# 01 — Classes e Objetos

## 1. O que é uma classe?

Uma classe é uma definição que descreve dados e comportamentos de determinados objetos.

```python
class User:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}"
```

`User` é a classe.

```python
user = User("Joao")
```

`user` é uma instância da classe.

## 2. Instância

Cada instância possui seu próprio estado.

```python
first_user = User("Ana")
second_user = User("Carlos")
```

`first_user.name` e `second_user.name` pertencem a objetos diferentes.

## 3. `self`

`self` representa a instância que está executando o método.

```python
user.greet()
```

Conceitualmente, Python executa algo equivalente a:

```python
User.greet(user)
```

Por isso:

```python
def greet(self):
```

recebe a própria instância.

## 4. Atributo de instância

É criado normalmente dentro de `__init__`.

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
```

Cada produto possui seus próprios valores.

## 5. Atributo de classe

Pertence à classe e pode ser compartilhado pelas instâncias.

```python
class Product:
    currency = "AOA"

    def __init__(self, name):
        self.name = name
```

Uso:

```python
print(Product.currency)
```

ou:

```python
product = Product("Keyboard")
print(product.currency)
```

## 6. Estado versus comportamento

Uma classe saudável normalmente representa uma responsabilidade clara.

```python
class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
```

`balance` representa estado.

`deposit()` representa comportamento.

## 7. Encapsulamento em Python

Python não possui encapsulamento rígido como algumas linguagens.

Por convenção:

```python
self._balance
```

indica que o atributo é interno.

O prefixo `__` ativa name mangling:

```python
self.__balance
```

Não deves usar `__` apenas para "esconder" dados. Primeiro pensa se uma API simples já resolve o problema.

## 8. Erro comum

Evita classes que fazem tudo:

```text
User
 ├── acesso à base de dados
 ├── validação HTTP
 ├── envio de email
 ├── geração de PDF
 └── regras de negócio
```

Isto cria alto acoplamento.

Prefere responsabilidades pequenas.

## 9. Regra mental

Pergunta:

> "Esta classe representa uma coisa coerente ou estou colocando várias responsabilidades dentro dela?"

## 10. Exercício rápido

Cria uma classe `Book` com:

- `title`;
- `author`;
- `pages`;
- método `is_long()` que retorna `True` quando tiver pelo menos 300 páginas.

Não avances para `dataclass` ainda.
