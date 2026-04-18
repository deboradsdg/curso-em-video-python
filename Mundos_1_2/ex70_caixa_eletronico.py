valori=int(input('Digite o valor a ser sacado'))
nota50 = valori // 50
valor = valori - (nota50 * 50)
nota20 = valor // 20
valor = valor - (nota20 * 20)
nota10 = valor // 10
nota1 = valor - (nota10 * 10)

print(f"Para Sacar {valori} você receberà:\n"
      f"{nota50} de R$50,00 \n"
      f"{nota20} de R$20,00 \n"
      f"{nota10} de R$10,00 \n"
      f"{nota1} de R$1,00")