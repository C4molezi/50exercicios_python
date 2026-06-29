# Crie duas funções: obter_lista_notas() (retorna uma lista de notas) e
# contar_reprovados(). A segunda deve chamar a primeira e retornar a con-
# tagem de notas abaixo de 7.
def obter_lista_notas() -> list[int]: return [10, 5, 7, 8, 7, 8, 0]
            
def contar_reprovados() -> int:
    return len([nota for nota in obter_lista_notas() if nota < 7])

# Exemplo
print(contar_reprovados())