nome= input('Digite seu completo: ').strip().upper()
reduzido= nome.split()

print(' Primeiro: {} Ultimo: {}' .format(reduzido[0], (reduzido[len(reduzido) -1])))