# Crie uma função obter_media(lista_notas)
#  que use um laço para somar as
# notas e retorne a média
def obter_media(lista_notas: list[int | float]) -> float:
    return round(sum(lista_notas)/len(lista_notas), 2)

# Exemplos
print(obter_media([2, 2, 2, 2]))
print(obter_media([5, 6, 5.3, 6, 6, 5.5]))