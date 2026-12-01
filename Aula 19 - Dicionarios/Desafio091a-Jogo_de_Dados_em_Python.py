from random import randint
import time
from operator import itemgetter

ranking = dict()
dados = {'jogador1':(randint(1,6)), 'jogador2':(randint(1,6)), 
         'jogador3':(randint(1,6)), 'jogador4':(randint(1,6))}

print('-=' * 50)
print('Valores sorteados:')
for k, v in dados.items():
    print(f'{k} tirou {v} no dado.')
    time.sleep(0.5)
print('-=' * 50)
print('  == RANKING DOS JOGADORES ==')
ranking = sorted(dados.items(), key=itemgetter(1), reverse=True)
for i, v in enumerate(ranking):
    print(f'{i+1}º lugar: {v[0]} com {v[1]}.')
    time.sleep(0.5)