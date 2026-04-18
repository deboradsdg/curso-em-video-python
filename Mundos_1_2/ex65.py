
cont=1
resposta="s"

n=int(input("Digite um numero"))
menor=n
maior=n
menor=n
soma=n
resposta=str(input("Deseja continuar [S/N]?")).upper()
if resposta == "S":
    while resposta not in "nN":
        n = int(input("Digite um numero"))
        if n > maior:
            maior = n
        if n < menor:
            menor = n
        cont +=1
        soma+=n
        resposta = str(input("Deseja continuar [S/N]?")).upper()
else:
    print("Acabou!")

media=soma/cont
print("A média é {}, o numero maior {} e o numero menor{}".format(media,maior,menor))
