# Crie uma função validar_credencial(usuario, senha, tentativas=3)
# que retorne True se usuario==’admin’ e senha==’1234’. Se o número de
# tentativas (opcional) for 0, retorne "Bloqueado"
def validar_credencial(
        usuario : str,
        senha : str,
        tentativas: int = 3) -> bool | str:
    if tentativas == 0:
        return 'Bloqueado'
    i = 0
    # i+1, pois a inserção dos argumentos conta como primeira tentativa
    while i+1 < tentativas: 
        if usuario == 'admin' and senha == '1234':
            return True
        else:
            print('Senha incorreta ou usuário incorreto.')
            usuario = input('Insira usuário: ')
            senha = input('Insira a senha: ')

        i += 1
    return 'Bloqueado'

# Exemplos
print(validar_credencial('admin', '1234'))
print(validar_credencial('robson', 'nero'))