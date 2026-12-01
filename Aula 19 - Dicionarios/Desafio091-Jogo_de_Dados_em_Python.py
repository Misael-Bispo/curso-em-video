from random import randint
import time

ranking = dict()
dados = {'jogador1':(randint(1,6)), 'jogador2':(randint(1,6)), 
         'jogador3':(randint(1,6)), 'jogador4':(randint(1,6))}

print('-=' * 50)
print('Valores sorteados:')
for k, v in dados.items():
    print(f'{k} tirou {v} no dado.')
    time.sleep(0.5)
print('-=' * 50)
print('RANKING DOS JOGADORES')
ranking = sorted(dados.items(), key=lambda item: item[1], reverse=True)
for c, (k, v) in enumerate(ranking, start=1):
    print(f'{c}º lugar: {k} com {v}.')
    time.sleep(0.5)