
numero=(int(input('Digite um numero: ')),int(input('Digite outro numero: ')),int(input('Digite mais um numero: ')),int(input('Digite o ultimo numero: ')))
print(f'Números Digitaods: {numero}')

print(f'O número 9 apareceu {numero.count(9)} vezes.')

if 3 in numero:
    print(f'O número 3 aparece na {numero.index(3) + 1} posição.')
else:
    print('Não temos 3 nessa seleção de números.')


print("Os números pares dessa seleção são: ", end='')
for n in numero:
    if n%2==0:
        print(n,end=' ')

