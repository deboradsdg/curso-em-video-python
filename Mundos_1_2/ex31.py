viagem = int(input("Qual a distancia de viagem? "))

if viagem <= 200:
    valor= viagem * 0.50

else:
    valor= viagem * 0.45

print('O valor da viagem é R${:.2f}'.format(valor))
