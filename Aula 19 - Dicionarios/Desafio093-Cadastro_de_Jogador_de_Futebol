dados = {}
gols = []
dados['Nome'] = (str(input('Nome do Jogador: ')))
partidas = int(input(f'Quantas partidas {dados['Nome']} jogou? '))

cont = 0
while cont < partidas:
    gols.append(int(input(f'Quantos gols na partida {cont}? ')))
    cont += 1
dados['gols'] = gols[:]
dados['golstotal'] = sum(gols)

print('-=' * 50)
print(dados)
print('-=' * 50)
for k, v in dados.items():
    print(f'O campo {k} tem o valor {v}')

print('-=' * 50)
print(f'O jogador {dados['Nome']} jogou {len(dados['gols'])} partidas.')
for c, k in enumerate(dados['gols']):
    print(f'    => Na partida {c}, fez {k} gols.')
print(f'Foi um total de {dados['golstotal']} gols')