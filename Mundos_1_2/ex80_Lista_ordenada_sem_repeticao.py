lista=[]


for c in range(0,5):
    num=(int(input(f"Digite um valor para a posição {c + 1}: ")))
    if c==0 or num>lista[-1]:
        lista.append(num)
        print(f' O numero {num} foi adicionado  ao final da lista!')
    else:
        pos=0
        while pos < len(lista):
            if num <= lista[pos]:
                lista.insert(pos, num)
                print(f'Adicionado na posição {pos+1} da lista')
                break
            pos+=1
print(f'Os valores digitados são {lista}')

