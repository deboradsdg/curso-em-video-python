vel=int(input("Digite a velocidade de um carro"))
if vel > 80:
    multa= (vel-80)*7
    print("você sera multado em : R$ {}!" .format(multa))

else:
    print('Voce esta dentro do limite permitido')

print("---FIM---")