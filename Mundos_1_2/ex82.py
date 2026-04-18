lista=[]
while op == 'S':
    num=int(input('Digite um numero: '))
    if num not in lista:
        lista.append(num)
        print('Número adicionado a lista')
    op= input('Deseja continuar? [S/N]').upper().strip()[0]

pares=[]
impares=[]

for num in lista:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print(f'A lista total de numeros é {lista}')
print(f'Os valores pares são: {pares}')
print(f'Os valores impares são: {impares}')