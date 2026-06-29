# Crie uma função unir_listas(lista1, lista2, unique=False).
#  Se unique for True,
#  a lista retornada deve conter apenas valores únicos das duas
# listas
def unir_listas(
        lista1: list[any],
        lista2: list[any],
        unique: bool = False) -> list[any]:
    if not unique: return lista1 + lista2
    else: return list(set(lista1 + lista2)) 

# Exemplos
print(unir_listas([1, 2, 3], [1, 2, 3, 4]))
print(unir_listas([1, 2, 3], [1, 2, 3, 4], True))