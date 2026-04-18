lado1 = float(input('Digite o primeiro lado: \n'))
lado2 = float(input('Digite o segundo lado: \n'))
lado3 = float(input('Digite o terceiro lado: \n'))

if lado1+lado2>lado3 and lado1+lado3>lado2 and lado3+lado2>lado1:
    if lado1==lado2 and lado3==lado1:
        print('As tres retas formam um triangulo equilátero')
    elif (lado1==lado2 and lado1!= lado3) or (lado2==lado3 and lado2!= lado1):
        print( 'As tres retas formam um triangulo Isoceles!')
    else:
        print("As tres restas forma um triangulo escaleno")
else:
    print('As retas não formam um triangulo')
