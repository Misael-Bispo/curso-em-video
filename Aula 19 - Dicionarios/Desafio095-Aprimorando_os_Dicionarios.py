dados = {}
gols = []
time = []

while True:
    dados.clear()
    gols.clear()
    dados['Nome'] = (str(input('Nome do Jogador: ')))
    partidas = int(input(f'Quantas partidas {dados['Nome']} jogou? '))

    cont = 0
    while cont < partidas:
        gols.append(int(input(f'Quantos gols na partida {cont}? ')))
        cont += 1
    dados['gols'] = gols[:]
    dados['golstotal'] = sum(gols)

    time.append(dados.copy())

    while True:
        escolha = input('Quer continuar? [S/N] ').upper()[0]
        if escolha in 'SN':
            break
        print('ERRO! Pro favor, digite apenas S ou N.')
    if escolha == 'N':
        break

print('-=' * 50)
print(f'A lista completa é {time}')
print('-' * 100)
print(f'{"Cod":<5}{"Nome":<20}{"Gols":<20}{"Total":<10}')

print('-' * 100)
for k, v in enumerate(time):
    print(f'{k:<5}{v['Nome']:<20}{v['gols']!s:<20}{v['golstotal']:<10}')
print('-' * 100)

while True:
    opc = int(input('Mostrar dados de qual jogador? (999 interrompe): '))
    if opc == 999:
        print('FINALIZANDO...')
        break
    if opc <= len(time) - 1:
        print(f'-- LEVANTAMENTO DO JOGADOR {time[opc]['Nome']}:')
        for k, v in enumerate(time[opc]['gols']):
            print(f'No jogo {k+1} fez {v} gols.')
    else:
        print(f'ERRO! Não existe jogador com código {opc}!')
print('<< VOLTE SEMPRE! >>')