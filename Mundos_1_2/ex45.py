import random
jokenpo = ['PEDRA', 'PAPAEL', 'TESOURA']

computador = random.choice(jokenpo)
jogador= input(' Digite sua escolha entre Pedra, Papel e Tesoura: ').upper().strip()

print(' Computador = {} X sua escolha {}'. format(computador, jogador))

if jogador == computador:
    print('Jogo empatado')
elif (jogador == 'PEDRA' and computador == 'TESOURA') or (jogador == 'PAPAEL' and computador == 'PEDRA') or (jogador == 'TESOURA' and computador == 'PAPAEL'):
    print('Você ganhou!!')
else:
    print('Você perdeu!!')