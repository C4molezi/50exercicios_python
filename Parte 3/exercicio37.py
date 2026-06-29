# Crie uma função detalhes_produto(item, quantidade=1) 
# com parâmetro
# opcional que retorne a lista [item, quantidade].
def detalhes_produto(item: str, quantidade: int = 1) -> list[str, int]:
    return [item, quantidade]

# Exemplos
print(detalhes_produto('banana', 6))
print(detalhes_produto('esponjas', 10))