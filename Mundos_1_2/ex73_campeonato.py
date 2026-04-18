brasileirao= ('Palmeiras', 'Flamengos', 'Cruzeiro', 'Mirassol', 'Botafogo', 'Bahia', 'Fluminense', 'São Paulo', 'Vasco', 'Bragantino', 'Gremio', 'Ceará', 'Corinthians', 'Atletico Mineiro', 'Internacional', 'Santos', 'Vitoria', 'Fortaleza', 'Juventude', 'Sport')

print(f'Os times das 20 primeiras posições no Brasileirão são {brasileirao}')
print(f'Os 5 primeiros colocados são: {brasileirao[:5]}')
print((f'Os 5 últimos colocados são: {brasileirao[-5:]}'))
print(f'O Bahia ocupa a {brasileirao.index("Bahia")+1} posição')
print(f'Os times em ordem alfabética: {sorted(brasileirao)}')