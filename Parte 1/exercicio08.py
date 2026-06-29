# Crie uma função somar_ate_cinco() que use um laço de repetição para somar os
# números inteiros de 1 a 5 e retorne o resultado da somatória.
def somar_ate_cinco() -> int:
    soma = 0
    for nro in [1, 2, 3, 4, 5]: soma += nro
    return soma

# Exemplo
print(somar_ate_cinco())