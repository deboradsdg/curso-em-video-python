from random import randint


while True:
    comp= randint(0,100)
    jog= int(input("Escolha seu numero:"))
    jogpi= str(input('você deseja par ou impar?[P/I]')).strip().upper()[0]
    if jogpi not in "PI":
        jogpi = str(input('você deseja par ou impar?[P/I]')).strip().upper()[0]
    if jogpi == 'P':
        s=comp+jog
        if s % 2 == 0:
            print(f'Escolha do computador: {comp} Você venceu!!')
        else:
            print(f'Escolha do computador: {comp} Você perdeu!!')
            break
    if jogpi == 'I':
        s=comp-jog
        if s % 2 == 0:
            print(f'Escolha do computador: {comp} Você perdeu!')
            break
        else:
            print(f'Escolha do computador: {comp} Você venceu!')