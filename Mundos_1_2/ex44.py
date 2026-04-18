valor= float(input('Digite sua valor do produto: '))
print(''' Essas são as opções de pagamento:
[1] á vista em dinheiro ou cheque
[2] á vista no cartão
[3] em 2x no cartão
[4] 3 ou mais vezes no cartão''')
opcao= int(input('Digite a forma de pagamento escolhida:'))

if opcao == 1:
    valorfinal= valor-0.1*valor
    print(' Você teve um desconto de 10% seu valor final é R$ {:.2f}'.format(valorfinal))
elif opcao == 2:
    valorfinal= valor-0.05*valor
    print(' Você teve um desconto de 5% e o valor final é R$ {:.2f}'.format(valorfinal))
elif opcao == 3:
    parcela = valor/2
    print(' O valor do produto permanece o mesmo e o valor da sua parcela é R${:.2f}'.format(parcela))
elif opcao == 4:
    qparcela = int(input('Digite a quantidade de parcelas: '))
    valorfinal= valor+(valor*0.2)
    parcela = valorfinal/qparcela
    print('O valor final da sua compra é {:.2f} divido em {} parcelas de R$ {:.2f}'.format(valorfinal, qparcela, parcela))
else:
    print('Opção invalida')