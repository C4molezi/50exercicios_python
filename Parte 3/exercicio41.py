# Crie uma função inverter_elementos_de_lista(lista_a) que retorne uma
# nova lista onde todos os elementos da lista_a estão em ordem reversa. Não
# use o método .reverse() ou [::-1].
def inverter_elementos_de_lista(lista_a: list[any]) -> list[any]:
    i = -1
    nova_lista = []
    while i != -(len(lista_a)+1):
        nova_lista.append(lista_a[i])
        i -= 1
    return nova_lista

# Exemplos
print(inverter_elementos_de_lista([1, 2, 3, 4]))
print(inverter_elementos_de_lista([1, 2, 3, 4, 'abcd']))
