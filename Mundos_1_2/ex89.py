total=list()
temp=list()
notas=list()
op = 'S'
while op == 'S':
    nome=str(input('Nome do aluno: '))
    temp.append(nome)
    nota1=float(input('Nota 1: '))
    notas.append(nota1)
    nota2=float(input('Nota 2: '))
    notas.append(nota2)
    media=sum(notas)/len(notas)
    temp.append(notas[:])
    temp.append(media)
    total.append(temp[:])
    temp.clear()
    notas.clear()
    op=str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
    while op not in 'SN':
        print("Opção inválida, digite apenas S ou N!")
        op = str(input('Deseja continuar? [S/N] ')).upper().strip()[0]
    if op == 'N':
        break
print('-='*30)
print(f'{"Boletim":^30}')
print('-='*30)
print('Nº   NOME   MEDIA')
for i in range(0, len(total)):
    print(f'{i}   {total[i][0]}   {total[i][2]}')
i=0
while True:
    i=int(input('Digite o numero do aluno para ver as notas (999 para sair): '))
    if i>len(total):
        print("opção invalida, digite novamente")
        continue
    if i==999:
        break

    print(f' As notas de {total[i][0]} são: {total[i][1]}')

print()
print('Codigo do professor')

ficha=list()
while True:
    nome= str(input('Nome do aluno: '))
    nota1=float(input('Nota 1: '))
    nota2=float(input('Nota 2: '))
    media=(nota1 + nota2)/2
    ficha.append([nome, [nota1, nota2], media])
    resp=str(input('Quer continuar? [S/N] ')).upper().strip()[0]
    if resp in 'N':
        break
print('-='*30)
print(f'{"Nº":<4{"Nome":<10}{'Média':>8}}')
print('-'*26)
for i, a in enumerate(ficha):
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')
