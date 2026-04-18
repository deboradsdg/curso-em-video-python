jogador = dict()
todosjogadores = list()

while True:
    jogador['Nome'] = str(input('Nome do jogador: '))
    partidas = int(input(f'Quantas partidas {jogador["Nome"]} jogou? '))
    jogador['gols'] = list()
    somagols = 0
    for c in range(0, partidas):
        gols_na_partida = int(input(f'Quantos gols na partida {c + 1}? '))
        jogador['gols'].append(gols_na_partida)
        somagols += gols_na_partida
    jogador['total'] = somagols
    todosjogadores.append(jogador.copy())
    op=str(input('Deseja continuar? [S/N] ').upper().strip().split()[0])
    if op == 'N':
        break
print('-='*20)
print(todosjogadores)
print('-='*20)
print(f"{'Nº':<4}{'Jogador':<10}{'Gols':<15}{'Total':>4}")
print('-'*40)
for c in range(0, len(todosjogadores)):
    print(f'{c:<4}{todosjogadores[c]["Nome"]:<10}{str(todosjogadores[c]["gols"]):<15}{todosjogadores[c]["total"]:>4}')

print('-'*40)
while True:
    i=int(input('Digite o numero do jogador  (999 para sair): '))
    if 999>i>len(todosjogadores):
        print("opção invalida, digite novamente")
        continue
    if i==999:
        break
    print(f'LEVANTAMENTO DO JOGADOR {todosjogadores[i]["Nome"]}')
    for c in range(0, len(todosjogadores[i]['gols'])):
        print(f' No jogo {c+1} fez {todosjogadores[i]["gols"][c]} gols.')
    print('-' * 40)




