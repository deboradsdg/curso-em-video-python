from datetime import date

atual= date.today().year
nasc= (int(input('Insira o ano de nascimento: ')))
idade= atual - nasc

if idade == 18:
    print('Você precisa se apresentar imediatamente!')

elif idade < 18:
    print('Você não precisa se alistar, somente daqui a {} anos'.format(18-idade))

elif idade > 18:
    print('voce deveria ter se alistado a {} anos, procure o exercito para regularizar sua situação'.format(idade-18))