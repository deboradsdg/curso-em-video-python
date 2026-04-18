print("___"*10)
print("Loja da Débora")
mm=0
barato=0
cont=0
total=0
while True:
    print("___" * 10)
    nome = input('Digite o Nome do produto: ')
    valor = float(input('Digite o Valor do produto: '))
    total+=valor
    cont+=1
    if cont==1:
        barato=valor
        baraton= nome
    if valor<barato:
        barato=valor
        baraton= nome
    if valor>1000.00:
        mm+=1
    o= str(input('Deseja continuar ? [S/N]: ')).strip().upper()[0]
    if o not in "SsNn":
        o = str(input('Deseja continuar ? [S/N]: ')).strip().upper()[0]
    if o == 'N':
        break


print("___"*10)
print(f"Total de {mm} produtos com mais de 1000 reais")
print(f'O produto mais barato foi {baraton}')
print(f"Total de {total} produtos comprados")
print(f"Valor total da compra: {total}")