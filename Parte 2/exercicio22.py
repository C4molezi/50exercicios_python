# Crie uma função contar_pares(lista_numeros)
# que use um laço e o operador
# % para contar e retornar quantos números pares
# existem na lista
def contar_pares(lista_numeros: list[int | float]) -> int:
    return len([nro for nro in lista_numeros if nro % 2 == 0])

# Exemplos
print(contar_pares([2, 2, 6, 4]))
print(contar_pares([1, 1.5, 1, 1]))