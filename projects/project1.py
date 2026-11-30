def letra_espacos(nome):
    return all(letra.isalpha() or letra == ' ' for letra in nome)

def sobrenome(nome):
    palavras = nome.split()
    return len(palavras) >= 2

while True:
    name_comp = input('Digite o nome completo: ')

    if not letra_espacos(name_comp):
        print('Nome invalido! Nao pode conter numeros ou caracteres especiais.\nTente novamente!')

    elif not sobrenome(name_comp):
        print('Deve conter pelo menos um nome com pelo menos um sobrenome\nTente novamente!')

    else:
        break
nome_completo = ( ).join(name_comp.split()).title()



print('Nome completo: {}'.format(nome_completo))

