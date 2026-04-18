frase = input('Digite uma frase: ').strip().upper()
frasesemespaco = frase.replace (" ","")

fraseinvertida=frasesemespaco[::-1]

if frasesemespaco == fraseinvertida:
    print('A frase é Palindromo')
else:
    print('a frase não é palindromo')