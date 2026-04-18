op= 'S'
lista = list()

while op == 'S':
    num=int(input('Digite um numero: '))
    if num not in lista:
        lista.append(num)
        print('Número adicionado a lista')
    else:
        print('O número já está na lista, por tanto não foi adicionado')
    op= input('Deseja continuar? [S/N]').upper().strip()[0]

lista.sort()
print(f'Os números adicionados são: {lista}')
