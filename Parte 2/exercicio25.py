# Crie uma função eh_primo(numero)
#  que use um laço para verificar e retornar
# True se o número for primo, e False caso contrário
def eh_primo(numero: int) -> bool:
    if numero == 1 or numero == 0:
        return False
    for divisor in range(2, numero):
        if numero % divisor == 0:
            return False
    return True

# Exemplos
print(eh_primo(12))
print(eh_primo(43))