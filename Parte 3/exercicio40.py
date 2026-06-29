# Crie uma função validar_e_dividir(n1, n2) que use if/else para garantir
# que n2 não seja zero. Se n2 for zero, retorne uma mensagem de erro; caso
# contrário, retorne a divisão
def validar_e_dividir(n1: float, n2: float) -> float:
    if n2 == 0: raise ZeroDivisionError('Não dividirás por 0.')
    return n1 / n2

# Exemplos
print(validar_e_dividir(2, 2))
print(validar_e_dividir(1, 0))