extenso= ('zero','um', 'dois', 'três', 'quatro', 'cinco', 'seis', 'sete', 'oito', 'nove', 'dez', 'onze', 'doze', 'treze', 'quatorze', 'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenova', 'vinte')

numero= int(input("Digite um numero:"))
while True:
    if(numero<0 or numero>20):
        numero= int(input("Digite um numero:"))
    else:
        print(f"Você digitou o número {extenso[numero]}")
        break