maior=0
menor=0

for c in range (1,8,1):
    idade=int(input("digite a idade da {} pessoa".format(c) ))
    if idade >= 18:
        maior += 1
    else:
        menor += 1
print( 'No grupo temos {} pessoas maiores de idade e {} pessoas menores de idade'.format(maior,menor))
