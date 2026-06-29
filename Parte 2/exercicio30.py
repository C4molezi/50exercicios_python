# Crie uma função primeira_letra_maiuscula(palavra)
# que retorne a palavra
# com a primeira letra em maiúscula
# se a palavra não for vazia
def primeira_letra_maiuscula(palavra: str) -> str:
    if palavra: return palavra.capitalize()
    
# Exemplos
print(primeira_letra_maiuscula('trigo'))
print(primeira_letra_maiuscula('banana'))
print(primeira_letra_maiuscula(''))