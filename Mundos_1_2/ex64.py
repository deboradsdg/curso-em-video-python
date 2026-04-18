cont=0
soma=0
n=0

while n!=999:
    n=int(input("Digite um numero: "))
    if n!=999:
        cont+=1
        soma+=n
    else:
        print('terminou')

print('Você pediu {} numeros e a soma entre eles é {}'.format(cont,soma))