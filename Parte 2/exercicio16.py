# Crie uma função maior_de_tres(n1, n2, n3) que retorne o maior valor entre
# os três números recebidos.
def maior_de_tres(n1 : int | float, n2 : int | float, n3: int | float) -> int | float:
    if  n1 >= n2 and n1 >= n3: return n1
    elif n2 >= n1 and n2 >= n3: return n2
    elif n3 >= n1 and n3 >= n2: return n3

# Exemplos
print(maior_de_tres(10, 20, 30))
print(maior_de_tres(10, 25.5, 20))