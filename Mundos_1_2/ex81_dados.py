lista=[]
while op == 'S':
    num=int(input('Digite um numero: '))
    if num not in lista:
        lista.append(num)
        print('Número adicionado a lista')
    op= input('Deseja continuar? [S/N]').upper().strip()[0]

quantidade= len(lista)
print(f'Foram digitados {quantidade} números na lista')
lista.sort(reverse=True)
print(lista)
if 5 in lista:
    print("O numero 5 está na lista")
else:
    print("O numero 5 não está na lista")