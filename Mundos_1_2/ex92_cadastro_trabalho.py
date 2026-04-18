from datetime import date
trabalhador=dict()

trabalhador['Nome']= str(input('Nome: '))
nasc= int(input('Ano de Nascimento: '))
trabalhador['Idade']= (date.today().year - nasc)
trabalhador['CTPS']= int(input('CTPS(se ainda não tiver CTPS digite 0): '))

if trabalhador['CTPS']!=0:
    trabalhador['Ano de contratação']= int(input("Digite o ano de contratação: "))
    trabalhador['Salário'] = float(input("Digite o salario: "))

    tempodetrabalho= date.today().year - trabalhador['Ano de contratação']
    anosatrabalhar= int(35 - tempodetrabalho)
    trabalhador['Idade da aposentadoria'] = trabalhador['Idade'] + anosatrabalhar

for k, v in trabalhador.items():
    print(f'{k}: {v}')