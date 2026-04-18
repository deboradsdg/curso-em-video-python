pessoas= list()
temp= list()
maior=menor=0
pesadas=list()
leves= list()
op = 'S'

while (op == 'S'):
    temp.append(str(input("Digite um nome:")))
    temp.append(float(input("Digite um peso:")))
    pessoas.append(temp[:])
    temp.clear()
    op=str(input('Deseja continuar? [S/N] ')).strip().upper()[0]

maior=menor=pessoas[0][1]

for p in range(0, len(pessoas)):
    if pessoas[p][1]>maior:
        maior=pessoas[p][1]
    if pessoas[p][1]<menor:
        menor=pessoas[p][1]

for p in range(0, len(pessoas)):
    if pessoas[p][1]==maior:
        pesadas.append(pessoas[p][0])
    if pessoas[p][1]==menor:
        leves.append(pessoas[p][0])


print(f'Você cadastrou  {len(pessoas)} pessoas.')

print(f'O maior peso foi {maior}KG e as pessoas com esse peso são {pesadas}')
print(f'O menor peso foi {menor}KG e as pessoas que tem esse peso são {leves}')