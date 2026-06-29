# Crie uma função remover_todos(lista_alvo, elemento) que use um laço
# para remover todas as ocorrências de um elemento específico da lista_alvo,
# retornando a lista limpa
def remover_todos(lista_alvo: list[any], elemento: any):
    return [nao_elemento for nao_elemento in lista_alvo if nao_elemento != elemento]

# Exemplos
print(remover_todos([1234, 1234, 1234, 1234, 0, 1, 2, 3], 1234))
print(remover_todos([0, 1, 2, 3, 'a'], 'a'))