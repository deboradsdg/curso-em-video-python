maior = 0
menor = 0

for c in range(1,6,1):
    peso=float(input("Digite o peso da pessoa nº{}".format(c)))
    if c == 1:
        maior = peso
        menor = peso
    else:
        if peso > maior:
            maior = peso
        if peso < menor:
            menor = peso
print('A pessoa com maior peso, pesa {:.2f}'.format(maior))
print('A pessoa com menor peso, pesa {:.2f}'.format(menor))
