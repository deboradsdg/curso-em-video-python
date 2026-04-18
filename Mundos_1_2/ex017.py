from math import sqrt, pow

cateto1=float(input('Digite o cateto oposto'))
cateto2=float(input('Digite o cateto adjacente'))

hipotenusa=sqrt(pow(cateto1,2)+pow(cateto2,2))

print('A hipotenusa é {}' .format(hipotenusa))