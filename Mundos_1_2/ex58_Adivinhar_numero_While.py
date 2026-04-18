from random import randint
print('Vou pensar em um numero e você terá que acerta-lo')
print('---'*10)

computador = randint(0,10)

cont = 1
numero=int(input("Qual numero eu pensei? "))

while(numero!= computador):
    print('Você errou')
    numero = int(input("Qual numero eu pensei? "))
    cont +=1

print('você acertour com {} tentativas'. format(cont))
