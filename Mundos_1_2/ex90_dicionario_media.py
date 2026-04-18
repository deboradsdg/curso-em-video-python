aluno= dict()

aluno['nome'] = str(input('Digite o Nome do Aluno: '))
aluno['média']= float(input('Digite a Média do Aluno:'))

if aluno['média']>= 7:
    aluno['situação']= 'APROVADO'
else:
    aluno['situação']= 'Reprovado'
print("---"*10)
for k, v in aluno.items():
    print(f'{k} = {v}')

