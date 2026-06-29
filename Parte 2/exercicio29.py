# Crie uma função multiplicar_elementos(lista_a, lista_b)
#  que retorne
# uma nova lista com a multiplicação dos elementos correspondentes
# (assuma listas
# de mesmo tamanho)
def multiplicar_elementos(
        lista_a: list[int | float],
        lista_b: list[int | float]
        ) -> list[int | float]:
    return [a*b for a, b in zip(lista_a, lista_b)]

# Exemplos
print(multiplicar_elementos([1, 2, 3], [10, 20, 30]))
print(multiplicar_elementos([1, 2, 3], [1.5, 2, 5]))