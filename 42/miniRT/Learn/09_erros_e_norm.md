# Módulo 9 — Erros, Makefile, Norm e Memória

## Conceito

Esta parte é o que separa um projeto "funciona no meu ecrã" de um projeto que passa
na correção de pares. Os critérios do subject aqui são rígidos:

- **Nunca** pode dar segfault, bus error, double free — mesmo com input malicioso.
  Se acontecer, o projeto é considerado não-funcional (nota 0), mesmo que o
  raytracing esteja perfeito.
- **Zero memory leaks.** Todo `malloc` tem de ter o seu `free`, em todos os caminhos,
  incluindo os de erro.
- **Norm** aplica-se a mandatory e bónus (ficheiros de bónus incluídos na verificação).
- Erros de formato no `.rt` → `"Error\n"` + mensagem tua, saída limpa.

### Estratégia de gestão de erros

Cria uma função central de saída de erro que:
1. Liberta tudo o que já foi alocado até ao momento do erro.
2. Imprime `"Error\n"` seguido da tua mensagem (para `stderr`, é boa prática).
3. Faz `exit(1)`.

```c
void error_exit(char *msg, t_scene *scene)
{
    ft_putstr_fd("Error\n", 2);
    if (msg)
        ft_putendl_fd(msg, 2);
    if (scene)
        free_scene(scene); // percorre todas as listas ligadas e liberta
    exit(1);
}
```

**Regra prática**: sempre que criares uma struct com listas ligadas (luzes, objetos),
escreve a função `free_*` correspondente **no mesmo commit**. Não deixes para depois —
é o erro mais comum de "esqueci-me disto" em fase de entrega.

### Checklist de robustez do parser

- Linha com identificador desconhecido → erro.
- Número de campos errado para o tipo → erro.
- Vetor de orientação/normal/eixo fora de `[-1,1]` em algum componente → erro.
- Cor fora de `[0,255]` ou não inteira → erro.
- `A` ou `C` duplicados → erro.
- Ficheiro sem extensão `.rt` → erro.
- Ficheiro inexistente ou sem permissão de leitura → erro.
- FOV fora de `[0,180]` → erro.

### Makefile — checklist de requisitos

- Regras: `$(NAME)`, `all`, `clean`, `fclean`, `re`, e `bonus` se submeteres bónus.
- Flags: `-Wall -Wextra -Werror`, compilador `cc`.
- Sem relink desnecessário (usa dependências corretas, não recompiles tudo sempre
  que mexes num ficheiro só).
- Se usas `libft`, copia as fontes + Makefile da libft para `libft/` e compila-a
  a partir do Makefile do projeto principal (chamando o Makefile da libft).
- Ficheiros de bónus em `_bonus.c`/`_bonus.h`, compilados apenas com `make bonus`.

## Exercício

1. Escreve `error_exit` e todas as `free_*` associadas (scene, lights, objects).
2. Passa o parser do módulo 2 por todos os casos da checklist acima, um `.rt` de
   teste por caso (podes juntar isso à pasta `scenes/` como `scenes/errors/`).
3. Corre `valgrind --leak-check=full ./miniRT scenes/erros/qualquer.rt` (ou
   equivalente no teu SO) e confirma "no leaks are possible" mesmo nos caminhos
   de erro.
4. Escreve o `Makefile` seguindo a checklist. Testa `make`, `make clean`,
   `make fclean`, `make re`, duas vezes seguidas, para confirmar que não há
   relink desnecessário na segunda `make` sem alterações.
5. **Critério de sucesso**: todos os `.rt` de erro dão `"Error\n"` + mensagem, sem
   crash, sem leak; o Makefile cumpre a checklist; `norminette` (ou equivalente)
   não acusa nada nos `.c`/`.h` do mandatory.

Só depois disto estar sólido é que vale a pena avançar para `10_bonus.md`.
