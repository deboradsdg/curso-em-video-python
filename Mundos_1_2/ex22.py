nome = input('Digite um nome: ')

print(nome.upper())
print(nome.lower())
print(len(nome))
espacos = nome.count(' ')

tamanho= len(nome) - espacos

print('Tamanho da string sem espaços: {}'.format(tamanho))

divida=nome.split()

print('A quantidade de letras do primeiro nome é {}'.format(len(divida[0])))