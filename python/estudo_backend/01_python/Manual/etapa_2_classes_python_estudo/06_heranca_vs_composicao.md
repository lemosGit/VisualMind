# 06 — Herança vs Composição

## 1. Herança

Herança representa uma relação do tipo:

```text
é um
```

Exemplo:

```text
LinuxInjector é um KeyboardInjector
WindowsInjector é um KeyboardInjector
```

## 2. Exemplo

```python
class Animal:
    def speak(self):
        raise NotImplementedError


class Dog(Animal):
    def speak(self):
        return "woof"
```

`Dog` herda de `Animal`.

## 3. Benefícios da herança

Pode ser adequada quando:

- existe uma relação conceitual forte;
- existe uma interface comum;
- subclasses realmente respeitam o contrato da classe base;
- polimorfismo é importante.

## 4. Problema da herança

Herança cria acoplamento.

Se a classe base muda, subclasses podem ser afetadas.

Também é fácil criar hierarquias artificiais:

```text
Animal
 └── Mammal
      └── Worker
           └── SpecialWorker
```

Só para reutilizar código.

## 5. Composição

Composição significa que um objeto possui outro objeto para realizar uma responsabilidade.

```python
class Computer:
    def __init__(self, keyboard):
        self.keyboard = keyboard
```

O computador não precisa herdar de teclado.

Ele usa um teclado.

## 6. Regra mental

Pergunta:

```text
"É realmente um?"
```

Se não, talvez seja composição.

Outra pergunta:

```text
"Posso trocar este comportamento sem mudar a classe?"
```

Se sim, composição + interface costuma ser uma boa candidata.

## 7. Exemplo Strategy

```text
Application
    |
    +---- KeyboardInjector
             |
             +---- LinuxInjector
             +---- WindowsInjector
```

A aplicação depende da abstração.

A implementação concreta pode ser substituída.

## 8. Composição e Clean Architecture

Em Clean Architecture, o objetivo é reduzir dependências desnecessárias.

Uma classe de alto nível não deveria conhecer detalhes concretos quando pode depender de uma abstração.

Exemplo:

```python
class BarcodeService:
    def __init__(self, injector):
        self.injector = injector
```

O serviço recebe a dependência.

Isto facilita:

- testes;
- substituição de implementações;
- manutenção;
- isolamento do domínio.

## 9. Herança não é proibida

Não deves concluir:

> "Composição é sempre melhor."

A regra correta é:

> "Prefere composição quando ela representa melhor o domínio e reduz acoplamento."

## 10. Exercício

Imagina:

```text
LinuxInjector
WindowsInjector
MacInjector
```

Cria uma abstração `KeyboardInjector`.

Depois cria um serviço que recebe um `KeyboardInjector` no construtor.

O serviço não deve verificar:

```python
if linux:
```

nem:

```python
if windows:
```

Ele deve trabalhar através da interface.
