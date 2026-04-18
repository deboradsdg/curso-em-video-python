numero= int(input("Digite de qual numero voce deseja saber o Fatorial\n"))

print ("{}! = ".format(numero))
fatorial = 1

while numero > 0:
    print('{}'. format(numero), end='')
    print(' x ' if numero > 1 else ' = ', end='')
    fatorial *= numero
    numero -=1
print(fatorial)

