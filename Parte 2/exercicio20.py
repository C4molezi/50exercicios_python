# Crie uma função inverter_string(texto) que use um laço para retornar o texto
# na ordem inversa
def inverter_string(texto: str) -> str:
    return ''.join([caractere for caractere in texto[::-1]])

# Exemplos
print(inverter_string('oi bobo'))
print(inverter_string('onibus'))