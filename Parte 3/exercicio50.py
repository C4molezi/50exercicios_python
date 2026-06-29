# Crie uma função formatar_data(dia, mes, ano, separador="-") que use
# um parâmetro opcional para determinar o separador de data (ex: 25/12/2025
# ou 25-12-2025). Ao final, retorne a data formatada.
# Opcional / String
def formatar_data(dia : int, mes: int, ano: int, separador: str = '-') -> str:
    return f'{dia}{separador}{mes}{separador}{ano}'

# Exemplos
print(formatar_data(1, 4, 2025))
print(formatar_data(1, 4, 2025, '/'))