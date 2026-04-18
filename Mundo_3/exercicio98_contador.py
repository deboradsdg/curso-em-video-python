def contador (inicio, fim, passo):
    if (passo>0): 
        for c in range(inicio, fim+1, passo):
            print (f'{c} ')
    if (passo<0):
        for c in range(inicio, fim-1, passo):
            print (f'{c} ')
 

def lin():
    print('-' *30)
    
lin()    
contador(1, 10,1)
lin()
contador(10, 0, -2)
lin()

inicio=int(input("Digite o inicio da contagem "))
fim = int(input("Digite o final da contagem "))
passo = int(input("Digite o passo da contagem "))

contador (inicio, fim, passo)