num=int(input('Digite um numero'))
div=0

for c in range(2,num,1):
    if num%c==0:
        div+=1
        break
if div!=0:
    print("O numero não é primo")
else:
    print('O numero é primo')