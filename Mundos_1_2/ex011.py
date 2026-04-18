alturap=float(input("Digite a altura da parede em metros:"))
largura=float(input("Digite a largura da parede em metros:"))

area= alturap*largura
tinta=area/2

print('Para pintar a parede é necessario {:.2f} litros de tinta'.format(tinta))