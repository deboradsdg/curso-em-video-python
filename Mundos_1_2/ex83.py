expr = str(input('Digite a expressão: '))
pilha=[]

for l in expr:
    if l == '(':
        pilha.append('(')
    elif l ==')':
        if len(pilha) > 0:
            pilha.pop()
        else:
            pilha.append(')')
            break

if len(pilha) == 0:
    print('Sua expressão está valida')

else:
    print('Sua expressão não está valida')