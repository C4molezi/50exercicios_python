# Crie uma função calcular_distancia(ponto1, ponto2) onde ponto1 e
# ponto2 são listas com duas coordenadas [x, y]. A função deve calcular e
# retornar a distância Euclidiana entre os dois pontos
def calcular_distancia(
        ponto1: tuple[float, float],
        ponto2: tuple[float, float]) -> float:
    x1, y1 = ponto1
    x2, y2 = ponto2
    distancia = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    return round(distancia, 2)

# Exemplos
print(calcular_distancia((0, 0), (0, 1)))
print(calcular_distancia((0, 0), (0, 10)))