
soma=0
maior = 0
cont = 0
homemvelho=""

for c in range(1,5):
    nome = str(input('Digite o nome da {}º pessoa '.format(c)))
    idade = int(input('Digite a idade da {}º pessoa '.format(c)))
    sexo = input(" Qual sexo da pessoa (M/F): ").upper()

    soma += idade

    if sexo == 'M':
        if idade>maior:
            maior = idade
            homemvelho= nome
    else:
        if idade>20:
            cont+=1

media = soma/4
print('A média das idades do grupo é {}'.format(media))
print('O nome do homem mais velho é {}'.format(homemvelho))
print('Temos {} mulheres com mais de 20 anos'.format(cont))