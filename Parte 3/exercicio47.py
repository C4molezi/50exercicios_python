# Crie uma função converter_para_celsius(fahrenheit, precisao=2) que
# use um parâmetro opcional para formatar o número de casas decimais do resul-
# tado
# C = (F - 32) × 5/9
def converter_para_celsius(fahrenheit: int, precisao: int = 2) -> float:
    return round((fahrenheit - 32) * 5/9, precisao)

# Exemplos
print(converter_para_celsius(72))
print(converter_para_celsius(90))
