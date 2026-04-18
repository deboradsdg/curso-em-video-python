from random import randint
print('Vou pensar em um numero e você terá que acerta-lo')
print('---'*10)

computador = randint(0,5)

numero=int(input("Qual numero eu pensei? "))
if numero == computador:
    print("Parabéns, você acertou!!")

else:
    print('Você errou, o numero correto era: {}'.format(computador))
