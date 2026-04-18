def lin():
    print('-' *30)

def area(h,l):
    a= h*l
    print(f' A área de um terreno com {h} e {l} é de {a}m²')

lin()
print("Área do Terreno")
lin()
h = float(input(f' Digite a altura do terreno: '))
l= float(input(f'Digitie a largura do terreno: '))

area(h,l)