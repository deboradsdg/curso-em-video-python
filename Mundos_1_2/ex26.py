frase = input('Digite uma frase: ').upper().strip()

print('A letra A aparece {} vezes na frase.'.format(frase.count('A')))
print("A primeira posição de A é {}".format(frase.find('A')+1))
print('A ultima vez que o A aparece é na posição {}'.format(frase.rfind('A')+1))