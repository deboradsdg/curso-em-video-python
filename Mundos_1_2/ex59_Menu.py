

numero1= int(input("Digite o primeiro numero:"))
numero2 = int(input("Digite o segundo numero:"))
opcao=6
while opcao != 5:

    opcao= int (input('''Qual operação deseja fazer:
      [1] Soma
      [2] Subtração
      [3] Multiplicação
      [4] Divisão
      [5] Sair do programa \n''' ))

    if(opcao == 1):
        soma = numero1 + numero2
        print('A soma de {} e {} é {} \n'.format(numero1, numero2, soma))

    elif(opcao == 2):
        subtracao = numero1 - numero2
        print('A subtração entre {} e {} é {} \n'.format(numero1, numero2, subtracao))
    elif(opcao == 3):
        multiplicacao = numero1 * numero2
        print('A multiplicação entre {} e {} é {}\n'.format(numero1, numero2, multiplicacao))
    elif(opcao == 4):
        divisao = numero1 / numero2
        print('A divisão entre {} e {} é {}\n'.format(numero1, numero2, divisao))

print('Fim')
