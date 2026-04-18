a=0
b=1

n=int(input("Quantos numeros voce quer ver?"))
print('{} -> {} ->'.format(a,b), end='')

while n>0:
    c= a+b
    print ('{} ->'.format(c), end='')
    a=b
    b=c
    n-=1
print("Terminou")