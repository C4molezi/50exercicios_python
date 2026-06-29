# Crie uma função verificar_idade_fixa() que defina idade = 15 e retorne
# "Aprovado" se idade >= 18, e "Reprovado" caso contrário.
def verificar_idade_fixa() -> str:
    idade = 15
    if idade >= 18: return 'Aprovado'
    return 'Reprovado' 
    
# Exemplo
print(verificar_idade_fixa())