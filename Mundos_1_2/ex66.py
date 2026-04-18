n = c = s = 0

while True:
    n=int(input('Digite um numero:  '))
    if n == 999:
        break
    s+=n
    c+=1
print(f'Foram digitados {c} numeros e a soma entre eles é {s}')