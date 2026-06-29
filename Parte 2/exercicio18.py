# Crie uma função contar_caractere(texto, caractere) que use um laço para
# countar e retornar quantas vezes o caractere aparece no texto
def contar_caractere(texto: str, caractere: str) -> int:
    return len([c for c in texto if c == caractere ])

# Exemplos
print(contar_caractere('amarelo', 'a'))
print(contar_caractere('olho sou novo', 'o'))