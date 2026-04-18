maiores = 0
homens = 0
mulheres_com_vinte = 0

while True:
    print('-'*10)
    idade = int(input('Digite a Idade '))
    sexo = str(input('Digite o sexo [M/F]: ')).strip().upper()[0]
    if sexo not in 'MmFf':
        sexo = str(input('Digite o sexo [M/F]: ')).strip().upper()[0]
    if sexo == 'M':
        homens += 1
    if sexo == 'F' and idade > 20:
        mulheres_com_vinte += 1
    if idade > 18:
        maiores += 1
    o= str(input('Deseja continuar ? [S/N]: ')).strip().upper()[0]
    if o not in "SsNn":
        o = str(input('Deseja continuar ? [S/N]: ')).strip().upper()[0]
    if o == 'N':
        break
print('_"*10')
print(f"Durante essa pesquisa tivemos {homens} Homens "
      f" {mulheres_com_vinte} mulheres com mais de 20 anos"
      f" {maiores} pessoas maiores que 18 anos")