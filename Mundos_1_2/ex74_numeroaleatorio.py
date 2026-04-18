from random import randint

#Minha resposta
a = randint(1,10)
b = randint(1,10)
c = randint(1,10)
d = randint(1,10)
numeros= (a, b, c, d)
maior= max(numeros)
menor= min(numeros)

print(f'os numeros são: {numeros}')
print(f'O maior numero é {maior}')
print(f' O menor numero é {menor}')

guanabara = (randint(1,20), randint(1,20), randint(1,20),randint(1,20),randint(1,20))
print('\nos numeros sorteados no segundo metodo foram: ', end='')
for n in guanabara:
    print(n, end=' ')

print(f'\nO maior numero Guanabara é {max(guanabara)}')
print(f'O menor número Guanabara é {min(guanabara)}')