## 1 - exercicio
#
## cria uma funcao retry(fn, tentativa = 3) que recebe ooutra funcao e a executar até tentativas, capturando exececoes
#
def criar_contador():

    contador = 0

    def incrementar():
        nonlocal contador
        contador +=1
        return (contador)

    return (incrementar)
#
#
#

contador = criar_contador()
print(contador())
print(contador())
print(contador())
print(contador())

#
#
# // #
