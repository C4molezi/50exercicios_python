# Crie uma função remover_duplicatas(lista_original) que use um laço para
# criar e retornar uma nova lista contendo apenas itens únicos da lista original.
def remover_duplicatas(lista_original: list[any]):
    lista_nova = []
    for i in lista_original:
        if i not in lista_nova: lista_nova.append(i)
    return lista_nova

# Exemplos
print(remover_duplicatas(['a', 'a', 'a']))
print(remover_duplicatas(['a', 'a', 1, 1]))