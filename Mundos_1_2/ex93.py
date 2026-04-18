jogador = dict()
jogador['Nome']= str(input('Nome do jogador: '))
partidas= int(input(f'Quantas partidas {jogador["Nome"]} jogou? '))
jogador['gols'] = list()

for c in range(0, partidas):
    jogador['gols'].append(int(input(f'Quantos gols na partida {c + 1}? ')))

jogador['total'] = sum(jogador['gols'])
print("=-"*20)
print(jogador)
print("=-"*20)
for k, v in jogador.items():
    print(f'O campo {k} tem o valor {v}')
print("=-"*20)
print(f"O Jogador {jogador['Nome']} jogou {partidas} partidas.")
for c in range(0, len(jogador['gols'])):
    print(f'=> Na partida {c+1}, marcou {jogador["gols"][c]} gols.')
print(f'Foi um total de {jogador["total"]} gols.')