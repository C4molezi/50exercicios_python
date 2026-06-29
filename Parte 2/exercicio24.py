# Crie uma função filtrar_palavras_longas(lista_palavras)
#  que retorne
# uma nova lista contendo apenas as palavras com mais de 5 letras
def filtrar_palavras_longas(lista_palavras: list[str]) -> list[str]:
    return [p for p in lista_palavras if len(p) > 5]

# Exemplos
print(filtrar_palavras_longas(['banana', 'limão', 'laranjinha']))
print(filtrar_palavras_longas(['justin bieber', 'matue', 'rihanna']))