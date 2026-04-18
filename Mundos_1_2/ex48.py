si=0

for c in range(3, 501, 3):
    if c%2!=0:
        print(c)
        si+=c

print('A soma de todos os numeros impares e multiplos de 3 é {}'.format(si))
