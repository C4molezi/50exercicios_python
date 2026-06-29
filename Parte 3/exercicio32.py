# Crie duas funções: obter_taxa() (retorna 0.10) e
# calcular_valor_final(base). A segunda função deve chamar a primeira
# para aplicar a taxa à base e retornar o valor final
def obter_taxa() -> float: return 0.10
# É a mesma coisa que criar uma variável obter_taxa = 0.10

def calcular_valor_final(base: int | float) -> int | float:
    return base + base*obter_taxa() 

# Exemplos
print(calcular_valor_final(40))
print(calcular_valor_final(20.5))