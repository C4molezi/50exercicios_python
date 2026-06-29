# Crie uma função verificar_minimo() que defina valor = 50 e retorne "Acima do
# Mínimo" se o valor for > 40, e "Abaixo do Mínimo" caso contrário.
def verificar_minimo() -> str:
    valor = 50
    if valor > 40: return 'Acima do Mínimo.'
    elif valor < 40: return 'Abaixo do Mínimo.'

# Exemplo
print(verificar_minimo())