total=list()
cada=dict()
somaidade=0
mulheres=list()
while True:
    cada["nome"]= str(input("Nome: "))
    cada["sexo"]= str(input("Sexo: ").upper().strip()[0])

    if cada['sexo'] in "F":
        mulheres.append(cada["nome"])

    cada["idade"]= int(input("Idade: "))
    somaidade += cada["idade"]
    total.append(cada.copy())
    resp=str(input("Deseja continuar? [S/N] ").upper().strip()[0])
    if resp in "Nn":
        break

media=somaidade/len(total)
print("=-"*20)
print(f'Temos {len(total)} pessoas cadastradas.')
print(f"A média de idade é igual a {media}")
print(f"Tivemos {len(mulheres)} mulheres cadastradas, são elas: {mulheres}")
print(f" As pessoas com idade acima da média são: ", end=" ")
for p in total:
    if p["idade"] > media:
        print(f" {p['nome']}", end= " ")
