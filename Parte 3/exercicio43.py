# Crie uma função normalizar_dados(lista_valores,
# max_valor_esperado=100) que use o parâmetro opcional para limitar
# qualquer valor da lista que o exceda ao max_valor_esperado, retornando a
# lista normalizada
def normalizar_dados(
        lista_valores: list[float],
        max_valor_esperado: float = 100) -> list[float]:
    return [nro for nro in lista_valores if nro <= max_valor_esperado]

# Exemplos
print(normalizar_dados([10, 25.5, 30, 40, 50], 30))
print(normalizar_dados([10, 20, 30, 40, 50], 11))
