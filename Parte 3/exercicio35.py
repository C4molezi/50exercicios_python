# Crie uma função somar_com_limite(numeros, limite=None) que some os
# números da lista, mas pare a soma se o total atingir ou ultrapassar um limite
# opcional
def somar_com_limite(
        numeros: list[int | float],
        limite: None | int | float = None) -> int | float:
    if limite is None: return sum(numeros)
    else:
        pre_limite = 0
        for nro in numeros:
            if pre_limite + nro > limite: return pre_limite
            pre_limite += nro

# Exemplos
print(somar_com_limite([10, 20]))
print(somar_com_limite([10, 20, 5, 3], 36))

            