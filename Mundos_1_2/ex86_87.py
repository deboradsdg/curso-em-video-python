matriz = list()
linha = list()
somapar = 0
soma3coluna=0
maior2coluna = 0

for i in range(0,3):
    for j in range(0,3):
        num=int(input(f'Digite um valor para [{i},{j}]: '))
        linha.append(num)
        if num % 2 == 0:
            somapar += num
    matriz.append(linha[:])
    linha.clear()

for i in range(0,3):
    for j in range(0,3):
        print(f'[{matriz[i][j]:^5}]', end='')
    print("")
maior2coluna=[1][0]

for i in range(0,3):
    soma3coluna+=matriz[i][2]
    if matriz[2][i]>maior2coluna:
        maior2coluna = matriz[1][i]


print(f'A soma dos valores pares é {somapar}')
print(f'A soma dos valores da 3ªcoluna é: {soma3coluna}')
print(f'O maior valor da segunda linha é: {maior2coluna}')
print("---"*30)
print("Resposta Guanabara")

matrizg = [[0,0,0], [0,0,0], [0,0,0]]

for l in range(0,3):
    for c in range(0,3):
        matrizg[l][c] = int(input(f'Digite um valor para [{l},{c}]: '))

for l in range(0,3):
    for c in range(0,3):
        print(f'[{matrizg[l][c]:^5}]', end='')
    print()