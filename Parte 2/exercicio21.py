# Crie uma função validar_senha(senha)
#  que retorne "Forte" se o comprimento
# da senha for maior que 8 caracteres,
#  e "Fraca" caso contrário
def validar_senha(senha: float | str) -> str:
    if len(senha) > 8: return 'Forte' 
    return 'Fraca'

# Exemplos
print(validar_senha('1234'))
print(validar_senha('123456789'))