# 02 — Método de Instância, `classmethod` e `staticmethod`

## 1. Os três tipos

Existem três formas principais de método:

```text
método de instância
    ↓
recebe self

classmethod
    ↓
recebe cls

staticmethod
    ↓
não recebe self nem cls
```

## 2. Método de instância

É usado quando a operação depende do estado de um objeto.

```python
class User:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello, {self.name}"
```

Uso:

```python
user = User("Joao")
user.greet()
```

Pergunta:

> Preciso dos dados desta instância?

Se sim, provavelmente é método de instância.

## 3. `@classmethod`

Recebe a própria classe através de `cls`.

```python
class User:
    def __init__(self, name):
        self.name = name

    @classmethod
    def guest(cls):
        return cls("Guest")
```

Uso:

```python
user = User.guest()
```

É muito usado como construtor alternativo.

## 4. Por que `cls` é importante?

Considere:

```python
class Admin(User):
    pass
```

Se `guest()` usa `cls`, chamar:

```python
Admin.guest()
```

pode produzir uma instância de `Admin`.

Isto preserva o comportamento de herança.

## 5. `@staticmethod`

Não recebe automaticamente uma instância nem a classe.

```python
class Math:
    @staticmethod
    def is_positive(value):
        return value > 0
```

Uso:

```python
Math.is_positive(10)
```

Use quando a função possui relação conceitual com a classe, mas não precisa de `self` nem `cls`.

## 6. Como decidir

### Método de instância

Use quando:

```text
preciso do estado do objeto
```

### `classmethod`

Use quando:

```text
preciso da classe
```

Casos comuns:

- construtores alternativos;
- factories;
- operações relacionadas ao tipo.

### `staticmethod`

Use quando:

```text
não preciso nem da instância nem da classe
```

Mas atenção: não transforme toda função auxiliar em `staticmethod`.

Se ela não pertence conceitualmente à classe, talvez deva ser uma função normal.

## 7. Comparação

```python
class User:
    total = 0

    def __init__(self, name):
        self.name = name
        User.total += 1

    def rename(self, name):
        self.name = name

    @classmethod
    def anonymous(cls):
        return cls("Anonymous")

    @staticmethod
    def valid_name(name):
        return bool(name.strip())
```

### `rename`

Precisa do objeto.

### `anonymous`

Precisa da classe.

### `valid_name`

Só precisa do argumento.

## 8. Erros comuns

### Erro 1

Usar `@classmethod` sem necessidade.

### Erro 2

Usar `@staticmethod` para esconder uma função que deveria estar fora da classe.

### Erro 3

Esquecer que `classmethod` recebe `cls`, não `self`.

## 9. Exercício

Cria uma classe `Temperature` com:

- método de instância para converter Celsius para Fahrenheit;
- `classmethod` `from_fahrenheit()`;
- `staticmethod` `is_valid()` para verificar se o valor recebido é numérico.

Depois explica por que cada método recebeu aquele decorator.
