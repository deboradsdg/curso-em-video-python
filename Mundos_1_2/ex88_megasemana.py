from random import randint
numjogos=(int(input('Quantos jogos de megasena você quer fazer? ')))
totaljogos= list()
cadajogo = []
palpite= 0


while numjogos > 0:
    while len(cadajogo) < 6:
        palpite = randint(1,60)
        if palpite not in cadajogo:
            cadajogo.append(palpite)
    cadajogo.sort()
    totaljogos.append(cadajogo[:])
    cadajogo.clear()
    numjogos = numjogos - 1


print('=-'*15)
print(f'{"Jogos Sorteados":^30}')
print('=-'*15)
i=1
for j in totaljogos:
    print(f'Jogo{i}: {j} ')
    i+=1
print('=-'*15)
print(f'{"FIM":^30}')
print('=-'*15)