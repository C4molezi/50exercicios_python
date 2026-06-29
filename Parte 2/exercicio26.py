# Crie uma função imprimir_tabuada(numero_user)
# que use um laço para gerar e re-
# tornar uma lista contendo a tabuada 
# do 1 ao 10 do número recebido
def imprimir_tabuada(numero_user: int) -> None:
    for nro_tabuada in range(1, 11):
        print(f'{numero_user} * {nro_tabuada} = {nro_tabuada * numero_user}')

# Exemplos
imprimir_tabuada(7)
imprimir_tabuada(10)