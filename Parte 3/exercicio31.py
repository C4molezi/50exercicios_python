# Crie uma função saudacao_personalizada
# (nome, cumprimento="Olá")
# que use o parâmetro opcional cumprimento
def saudacao_personalizada(nome: str, cumprimento: str = 'Olá') -> str:
    return f'{cumprimento}, {nome}.'

# Exemplos
print(saudacao_personalizada('Gabriel'))
print(saudacao_personalizada('Joana', 'Bom dia'))