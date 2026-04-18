ptermo= int(input("Digite o primeiro termo da progressão: "))
razao= int(input("Digite a razão da progressão: "))
resposta= 'A'
soma= ptermo

print(ptermo)

while resposta not in "N":
    ptermo+= razao
    soma= soma + ptermo
    print(ptermo)
    resposta=str(input('Deseja continuar [S/N]?')).upper()

print("Acabou a soma da sua PA é {}".format(soma))