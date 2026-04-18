n= int(input('Digite o numero desejado: '))
opcao= int(input(''' Escolha uma das opções para converter seu numero: 
                 (1) Sistema Binario 
                 (2) Sistema octal 
                 (3) Sistema hexadecimal '''))

if opcao == 1:
    print('{} convertido para Binario é igual á {}'.format(n,bin(n)[2:]))
elif opcao == 2:
    print('{} convertido ao Octal é igual à {}'.format(n, oct(n)[2:]))
elif opcao == 3:
    print('{} convertido a Hexadecimal é igual à {}'.format(n, hex(n)[2:]))

else:
    print("Opção invalida!")