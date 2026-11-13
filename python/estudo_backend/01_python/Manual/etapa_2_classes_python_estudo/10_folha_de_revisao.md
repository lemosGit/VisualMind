# Folha de Revisão — Classes

## Classes

Uma classe define estrutura e comportamento.

Uma instância é um objeto criado a partir da classe.

## Método de instância

```text
self
```

Usa quando precisas do estado da instância.

## Classmethod

```text
cls
```

Usa quando a operação está relacionada à classe.

Muito útil para:

- factories;
- construtores alternativos.

## Staticmethod

Não recebe automaticamente:

```text
self
cls
```

Usa apenas quando a função pertence conceitualmente à classe e não precisa da instância nem da classe.

## `__init__`

Inicializa uma instância já criada.

## `__new__`

Participa da criação da instância.

É mais avançado e normalmente não é necessário.

## Dataclass

Reduz boilerplate para classes predominantemente orientadas a dados.

Pode gerar:

```text
__init__
__repr__
__eq__
```

entre outros comportamentos.

## `__repr__`

Representação útil para desenvolvimento e debugging.

## `__eq__`

Define igualdade entre objetos.

## `is` vs `==`

```text
is → identidade
== → igualdade
```

## Herança

Relação:

```text
é um
```

Exemplo:

```text
LinuxInjector é um KeyboardInjector
```

## Composição

Relação:

```text
tem um
usa um
```

Exemplo:

```text
BarcodeService tem um KeyboardInjector
```

## ABC

Define um contrato para implementações.

## Strategy

Permite trocar comportamentos/algoritmos através de uma abstração comum.

## Dependency Injection

Uma dependência é fornecida ao objeto em vez de ser criada internamente.

Evita:

```python
self.injector = LinuxInjector()
```

Prefere:

```python
self.injector = injector
```

quando a arquitetura pede substituição/testabilidade.

## Modelo mental final

```text
                 Abstração
                     |
          ┌──────────┴──────────┐
          |                     |
      LinuxInjector       WindowsInjector
          ▲                     ▲
          └──────────┬──────────┘
                     |
               BarcodeService
                     |
                 dependency
                 injection
```

## Pergunta principal

Antes de criar uma classe, pergunta:

> Qual é a responsabilidade desta classe?

Antes de usar herança:

> Existe realmente uma relação "é um"?

Antes de usar composição:

> Quero poder trocar esta dependência?

Antes de usar `classmethod`:

> Preciso da classe?

Antes de usar `staticmethod`:

> Não preciso nem da instância nem da classe?

Antes de usar `__new__`:

> Estou realmente controlando a criação do objeto?

Antes de usar `dataclass`:

> Este objeto é principalmente dados com comportamento simples?
