# Crie uma função soma_intervalo(inicio, fim) 
# que use um laço para somar e
# retornar todos os números inteiros dentro do intervalo [inicio, fim]
def soma_intervalo(inicio:int, fim: int) -> int:
    soma = 0
    for nro in range(inicio + 1, fim): soma += nro
    return soma

# Exemplos
print(soma_intervalo(1, 5))
print(soma_intervalo(0, 101))