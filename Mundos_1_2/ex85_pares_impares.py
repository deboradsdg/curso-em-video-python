total= list()
pares= list()
impares= list()

total.append(pares)
total.append(impares)

for c in range(0,7):
    num=int(input(f'Digite um valor para a posição {c+1}: '))
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

pares.sort()
impares.sort()

print(f"Os números pares são {pares}")
print(f"Os números impares são {impares}")
print(f"Total: {total}")

professor=[[], []]
for c in range(0,7):
    num=int(input(f'Digite um valor para a posição {c+1}: '))
    if num % 2 == 0:
       professor[0].append(num)
    else:
        professor[1].append(num)
professor[0].sort()
professor[1].sort()

print(f"Os números pares são {professor[0]}")
print(f"Os números impares são {professor[1]}")
print(f"Total: {professor}")