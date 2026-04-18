km=float(input("Digite a quantidade de km: "))
diarias=int(input("Digite a quantidade de dias de carro alugado: "))

valor= km*0.15 + 60*diarias

print(('O total a ser pago é R${:.2f}'.format(valor)))