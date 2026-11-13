# 05 — `__repr__`, `__eq__` e Testes

## 1. `__repr__`

Serve para representar um objeto de forma útil para desenvolvimento e debugging.

Exemplo:

```python
class User:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"User(name={self.name!r})"
```

Agora:

```python
user = User("Joao")
print(user)
```

pode produzir uma representação útil.

## 2. `repr` deve ajudar o programador

Uma boa representação responde rapidamente:

```text
Que objeto é este?
Qual estado relevante ele possui?
```

Evita colocar informação secreta:

```text
password
token
secret
```

## 3. `__eq__`

Define igualdade entre objetos.

Sem uma implementação específica, duas instâncias diferentes normalmente não são iguais apenas porque possuem os mesmos dados.

Exemplo:

```python
class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return self.x == other.x and self.y == other.y
```

## 4. `NotImplemented`

Quando o outro objeto não é compatível, retornar `NotImplemented` permite que Python tente o protocolo correto de comparação.

Não confundas:

```python
return False
```

com:

```python
return NotImplemented
```

## 5. Dataclass

`@dataclass` pode gerar `__repr__` e `__eq__` automaticamente.

```python
@dataclass
class Point:
    x: int
    y: int
```

## 6. Por que isso ajuda nos testes?

Podes comparar objetos diretamente:

```python
assert Point(1, 2) == Point(1, 2)
```

Isso torna testes de domínio mais simples.

## 7. Identidade vs igualdade

São conceitos diferentes.

```python
first = Point(1, 2)
second = Point(1, 2)
```

```text
first is second
```

pergunta se é o mesmo objeto.

```text
first == second
```

pergunta se os objetos são considerados iguais.

## 8. Exercício

Cria uma classe `Product`.

Implementa:

- `__repr__`;
- `__eq__`.

Depois escreve testes para:

1. dois produtos iguais;
2. dois produtos diferentes;
3. comparação com outro tipo;
4. representação do produto.

Depois repete o exercício usando `@dataclass`.
