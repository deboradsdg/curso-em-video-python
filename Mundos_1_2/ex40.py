n1= float(input('Digite o valor da primeira nota: \n'))
n2 = float(input('Digite o valor da segunda nota: \n'))

media = (n1 + n2) / 2

if media<5:
    print('Sua média é {:.2f} e você esta REPROVADO, estude mais no proximo ano'.format(media))
elif media>=5 and media<7:
    print('Sua média é {:.2f} e você esta de RECUPERAÇÃO, estude mais para passar de ano'.format(media))
else:
    print('Sua média é {:.2f} e você esta APROVADO, Parabéns e boas ferias!!'.format(media))

