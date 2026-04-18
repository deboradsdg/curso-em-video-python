sp=0
cont=0

for c in range (0,6):
    n=int(input('Digite um numero: '))
    if n % 2 == 0:
        sp+=n
        cont+=1

print( 'Dos numeros digitados, tivemos {} numeros pares que somam {} '.format(cont,sp))