def maior(*num):
    cont = maior = 0
    for c in  num:
        cont +=1
        if(c> maior):
            maior=c
    print(f"Recebemos {len(num)} números e o maior numero é {maior}")
    

maior(2, 9, 4, 5, 7, 1)
maior(4, 7, 0)
maior(1, 2)
maior(6)
maior()
