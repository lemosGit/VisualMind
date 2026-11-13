# 03 — `__init__` vs `__new__`

## 1. A diferença fundamental

A ideia mais importante:

```text
__new__  → cria a instância
__init__ → inicializa a instância
```

Fluxo simplificado:

```text
chamada da classe
      ↓
__new__
      ↓
objeto criado
      ↓
__init__
      ↓
objeto inicializado
```

## 2. `__init__`

É o método que normalmente usamos.

```python
class User:
    def __init__(self, name):
        self.name = name
```

Ele recebe uma instância já criada e configura seu estado.

## 3. `__new__`

É um método especial responsável pela criação do objeto.

```python
class User:
    def __new__(cls, name):
        return super().__new__(cls)

    def __init__(self, name):
        self.name = name
```

Na maioria dos programas comuns, não precisas sobrescrever `__new__`.

## 4. Por que estudar `__new__`?

Porque alguns comportamentos especiais dependem da criação do objeto.

Exemplos:

- subclasses de tipos imutáveis;
- singletons;
- controle especializado de criação;
- mecanismos internos de algumas bibliotecas.

## 5. Imutabilidade

Tipos como `int`, `str` e `tuple` são imutáveis.

Quando crias:

```python
value = 10
```

não estás simplesmente criando um objeto mutável e depois preenchendo atributos.

Para subclasses de tipos imutáveis, `__new__` pode ser necessário.

## 6. Exemplo conceitual

```python
class PositiveNumber(int):
    def __new__(cls, value):
        if value < 0:
            raise ValueError("value must be positive")
        return super().__new__(cls, value)
```

A validação ocorre antes da instância existir como valor final.

## 7. Singleton

Um singleton tenta garantir que exista apenas uma instância.

Isso pode ser implementado com `__new__`, mas não significa que devas usar singleton em projetos normais.

Singleton frequentemente cria estado global difícil de testar.

## 8. Regra prática

Para o teu nível atual:

```text
90%+ dos casos → __init__
casos especiais → estudar __new__
```

Não uses `__new__` para parecer mais avançado.

## 9. Perguntas de revisão

1. Qual método participa da criação?
2. Qual método inicializa o objeto?
3. `__new__` deve ser usado em toda classe?
4. Por que tipos imutáveis podem precisar de `__new__`?

## 10. Exercício

Cria uma classe normal usando apenas `__init__`.

Depois cria uma subclasse de `int` chamada `PositiveNumber` que rejeita valores negativos usando `__new__`.

O objetivo é perceber a diferença, não criar uma arquitetura complexa.
