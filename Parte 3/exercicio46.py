# Crie uma função analisar_lista(dados, ignorar_negativos=True). Se
# ignorar_negativos for True, a função só deve somar os valores positivos da
# lista
def analisar_lista(
        dados: list[float],
        ignorar_negativos: bool = True) -> float:
    if ignorar_negativos: return sum([nro for nro in dados if nro > 0])
    return sum(dados)

# Exemplos
print(analisar_lista([10, 20.5, -3]))
print(analisar_lista([10, 20, -3], False))