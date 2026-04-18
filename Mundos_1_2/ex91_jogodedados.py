from random import randint
from time import sleep
from operator import itemgetter

jogadas= {'Jogador 1': randint(1, 6), 'Jogador 2': randint(1, 6), 'Jogador 3': randint(1, 6), 'Jogador 4': randint(1, 6)  }
print(jogadas)
jogadas_ordenadas = sorted(jogadas.items(), key=itemgetter(1), reverse=True)

print("\nRanking dos Campeões:")
i=1
for jogador, resultado in jogadas_ordenadas:
    print(f"{i}º Lugar para o {jogador}: {resultado} pontos")
    sleep(1)
    i+=1