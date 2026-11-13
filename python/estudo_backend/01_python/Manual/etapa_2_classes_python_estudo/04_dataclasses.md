# 04 — `@dataclass`

## 1. Problema que `dataclass` resolve

Classes de dados frequentemente repetem muito código:

```python
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __repr__(self):
        return f"Product(name={self.name!r}, price={self.price!r})"
```

`@dataclass` reduz esse boilerplate.

## 2. Exemplo

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float
```

Python gera automaticamente comportamentos úteis.

Por padrão, entre eles:

- `__init__`;
- `__repr__`;
- `__eq__`.

## 3. Tipagem

```python
@dataclass
class User:
    name: str
    age: int
```

As anotações ajudam ferramentas, leitores e analisadores estáticos.

Importante:

> Type hints não transformam automaticamente Python em uma linguagem estaticamente tipada.

## 4. Valores padrão

```python
@dataclass
class Product:
    name: str
    price: float = 0.0
```

## 5. `field`

Para valores mutáveis, evita:

```python
items: list = []
```

Prefere:

```python
from dataclasses import dataclass, field

@dataclass
class Cart:
    items: list[str] = field(default_factory=list)
```

Cada objeto receberá sua própria lista.

## 6. `frozen=True`

Pode ser usado quando queres uma estrutura imutável:

```python
@dataclass(frozen=True)
class Point:
    x: float
    y: float
```

Depois:

```python
point.x = 10
```

gera erro.

## 7. `order=True`

Pode gerar operações de ordenação, mas não uses automaticamente.

Só faz sentido quando existe uma ordem natural para o domínio.

## 8. `dataclass` não substitui classes normais

Usa `dataclass` quando o objeto é principalmente uma estrutura de dados com comportamento simples.

Não uses apenas porque é mais curto.

Uma entidade de domínio pode ser `dataclass`, mas suas invariantes e regras continuam sendo importantes.

## 9. Exemplo de domínio

```python
@dataclass
class PriceSnapshot:
    product_code: str
    price: float

    def is_valid(self):
        return self.price >= 0
```

Aqui temos dados e uma regra pequena.

## 10. Exercício

Cria:

```text
Product
    name
    price
    quantity
```

Depois implementa:

- `@dataclass`;
- `total_price()`;
- validação de preço;
- teste de igualdade entre dois produtos.

Depois compara com a mesma classe escrita sem `dataclass`.
