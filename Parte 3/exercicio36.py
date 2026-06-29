# Crie uma função filtrar_por_tamanho(lista_palavras,
# tamanho_minimo=1) que retorne uma lista contendo apenas palavras que
# atendam ou excedam o tamanho mínimo opcional
def filtrar_por_tamanho(
        lista_palavras: list[str],
        tamanho_minimo: int = 1) -> list[str]:
    return [p for p in lista_palavras if len(p) >= tamanho_minimo]

# Exemplos
print(filtrar_por_tamanho(['sixseven', 'ehtiro', '100nexo'], 7))
print(filtrar_por_tamanho(['', 'truco', 'trem']))