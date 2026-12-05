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
        gols.append(int(input(f'Quantos gols na partida {cont+1}? ')))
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
print('cod ', end='')
for i in dados.keys():
    print(f'{i:<15}', end='')
print()
print('-' * 100)
for k, v in enumerate(time):
    print(f'{k:>3} ', end='')
    for d in v.values():
        print(f'{str(d):<15}', end='')
    print()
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