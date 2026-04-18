valor= float(input("Digite o valor do imovel que gostaria de comprar: "))
salario= float(input("Digite o valor do salario: "))
duracao= int(input("Digite a quantidade de de anos do financiamento: "))

parcela=valor/(duracao*12)

if parcela<=0.3*salario:
    print('Emprestimo Aprovado!! valor da parcela igual a R${:.2f}'.format(parcela))

else:
    print(' Infelizmento o salario não alcança o valor de parcela, emprestimo negado!')