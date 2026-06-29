# Crie uma função somar_lista(numeros) que use um laço para somar e retornar
# todos os números de uma lista recebida
def somar_lista(numeros: list[int | float]) -> float:
    resultado = 0
    for nro in numeros: resultado += nro
    return resultado

# Exemplos
print(somar_lista([1234, 1, 1.5]))
print(somar_lista([0, -10, -1]))
