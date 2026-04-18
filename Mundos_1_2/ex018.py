import math

angulograus = float(input('Digite um angulo'))
anguloradi= math.radians(angulograus)

seno=math.sin(anguloradi)
cosseno=math.cos(angulograus)
tangente=math.tan(angulograus)

print('Dado o angulo {} temos seno igual a {:.2f} coseno igual a {:.2f} e tangente igual a {:.2f}' .format(angulograus, seno, cosseno, tangente))