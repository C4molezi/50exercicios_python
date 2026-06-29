# Crie duas funções: gerar_sequencia(tamanho) (retorna uma lista de 1 a
# tamanho) e obter_pares(). A segunda deve chamar a primeira e retornar
# apenas os números pares da lista gerada
def gerar_sequencia(tamanho: int) -> list[int]:
    return [nro for nro in range(1, tamanho)]

def obter_pares() -> list[int]:
    tamanho = int(input('Insira um tamanho: '))
    sequencia = gerar_sequencia(tamanho)
    return [nro for nro in sequencia if nro % 2 == 0]

# Exemplo
print(obter_pares())