# 07 — ABC, Strategy Pattern e Clean Architecture

## 1. ABC

`ABC` significa Abstract Base Class.

É uma forma de definir uma interface baseada em classes abstratas.

```python
from abc import ABC, abstractmethod

class KeyboardInjector(ABC):
    @abstractmethod
    def inject(self, text):
        pass
```

A classe define o contrato.

## 2. Implementações

```python
class LinuxInjector(KeyboardInjector):
    def inject(self, text):
        print(text)


class WindowsInjector(KeyboardInjector):
    def inject(self, text):
        print(text)
```

As implementações cumprem o mesmo contrato.

## 3. Strategy Pattern

Strategy significa encapsular algoritmos ou comportamentos intercambiáveis.

Exemplo:

```text
KeyboardInjector
       |
       +--- LinuxInjector
       |
       +--- WindowsInjector
```

O código que usa o injector não precisa conhecer os detalhes internos.

## 4. Composição

```python
class BarcodeService:
    def __init__(self, injector):
        self.injector = injector

    def send(self, barcode):
        self.injector.inject(barcode)
```

A dependência é recebida de fora.

Isto é uma forma de Dependency Injection.

## 5. Por que isso é importante?

Podemos testar:

```python
fake_injector = FakeInjector()
service = BarcodeService(fake_injector)
```

Sem precisar executar código real do sistema operacional.

## 6. Camadas

Uma estrutura possível:

```text
domain/
    entities/
    interfaces/

application/
    services/

infrastructure/
    keyboard/
        linux_injector.py
        windows_injector.py

presentation/
    ...
```

O domínio não deve depender de detalhes do sistema operacional.

## 7. Dependency Rule

Uma ideia central:

```text
detalhes → dependem de abstrações
não o contrário
```

A infraestrutura pode implementar uma abstração definida por uma camada mais estável.

## 8. O teu exemplo `KeyboardInjector`

O conceito pode ser visto assim:

```text
              KeyboardInjector
                     ▲
              ┌──────┴──────┐
              │             │
       LinuxInjector   WindowsInjector
```

O `BarcodeService` pode depender apenas de:

```text
KeyboardInjector
```

e não de:

```text
LinuxInjector
WindowsInjector
```

## 9. Anti-pattern

Evita:

```python
class BarcodeService:
    def __init__(self):
        self.injector = LinuxInjector()
```

Agora o serviço está acoplado ao Linux.

Melhor:

```python
class BarcodeService:
    def __init__(self, injector):
        self.injector = injector
```

## 10. Exercício

Implementa:

```text
KeyboardInjector
LinuxInjector
WindowsInjector
BarcodeService
FakeInjector
```

Requisitos:

- `KeyboardInjector` deve ser abstrata;
- `LinuxInjector` e `WindowsInjector` implementam `inject`;
- `BarcodeService` recebe o injector;
- `FakeInjector` deve permitir testar o serviço;
- nenhum `if` deve escolher o sistema operacional dentro de `BarcodeService`.

## 11. Pergunta arquitetural

Se amanhã aparecer:

```text
MacInjector
```

deves conseguir adicioná-lo sem modificar `BarcodeService`.

Se isso acontecer, o desenho está caminhando na direção correta.
