# Crie uma função substituir_caractere(texto, antigo, novo)
# que use um
# laço para substituir e retornar todas as ocorrências
#  do caractere antigo pelo novo
# no texto
def substituir_caractere(texto: str, antigo: str, novo: str) -> str:
    resultado = ""
    for caractere in texto:
        if caractere == antigo: resultado += novo
        else: resultado += caractere
    return resultado

# Exemplos
print(substituir_caractere('bananah', 'n', 'a'))
print(substituir_caractere('reta', 'r', 's'))