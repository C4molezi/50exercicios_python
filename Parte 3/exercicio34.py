# Crie uma função adicionar_lista_na_lista(lista_principal,
# lista_a_adicionar) que receba duas listas e use um laço para adi-
# cionar todos os elementos da segunda lista ao final da primeira,
#  retornando a
# lista principal.
def adicionar_lista_na_lista(
        lista_principal: list[any],
        lista_a_adicionar: list[any]) -> list[any]:
    for elemento in lista_a_adicionar: lista_principal.append(elemento)
    return lista_principal

# Exemplos
print(adicionar_lista_na_lista([], [10, 20, 30, 40]))
print(adicionar_lista_na_lista([1], [2, 3]))