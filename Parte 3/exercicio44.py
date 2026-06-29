# Crie uma função contar_caracteres_unicos(texto) que retorne o
# número total de caracteres únicos presentes na string (ignorando maiúscu-
# las/minúsculas). Não use o tipo set
def contar_caracteres_unicos(texto: str) -> int:
    lista_caracteres_unicos = []
    for caractere in texto:
        c = caractere.lower()
        if c not in lista_caracteres_unicos:
            lista_caracteres_unicos.append(c)
    return len(lista_caracteres_unicos)

# Exemplos
print(contar_caracteres_unicos('banana BBBBBBBBB'))
# espaço aqui também conta como caractere único
print(contar_caracteres_unicos('tenis'))

