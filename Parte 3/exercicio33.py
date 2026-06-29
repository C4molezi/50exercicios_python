# Crie uma função calcular_imposto(valor, taxa=0.15) 
# com parâmetro op-
# cional para a taxa
def calcular_imposto(valor: float, taxa: float = 0.15) -> float:
    return valor + valor*taxa

# Exemplos
print(calcular_imposto(10))
print(calcular_imposto(20, 0))