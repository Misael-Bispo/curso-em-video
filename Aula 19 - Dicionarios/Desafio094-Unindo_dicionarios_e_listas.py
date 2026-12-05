pessoas = {}
dados = []

while True:
    pessoas['Nome'] = (str(input('Nome do Jogador: ')))
    while True:
        pessoas['Sexo'] = (str(input('Sexo: [M/F]'))).upper()[0]
        if pessoas['Sexo'] in 'MF':
            break
        print('ERRO! Pro favor, digite apenas M ou F.')
    pessoas['Idade'] = (int(input('Idade: ')))

    dados.append(pessoas.copy())
    pessoas.clear()
    
    escolha = ''
    while escolha not in ('S', 'N'):
        escolha = input('Quer continuar? [S/N] ').strip().upper()[:1]
        if escolha not in ('S', 'N'):
            print('ERRO! Pro favor, digite apenas S ou N.')
    if escolha == 'N':
            break

print('-=' * 50)
print(dados)
tot = 0
for c in range(len(dados)):
    tot += dados[c]['Idade']
media = tot/len(dados)

print('-=' * 50)
print(f'A) Ao todo temos {len(dados)} pessoas cadastradas.')
print(f'B) A média de idade é de {media} anos.')
print(f'C) As mulheres cadastradas foram ',end='')
for c in range(len(dados)):
     if dados[c]['Sexo'] == 'F':
          print(f'{dados[c]['Nome']}', end=' ')
print(f'\nD) Lista das pessoas que estão acima da média:')
for c in range(len(dados)):
     if dados[c]['Idade'] > media:
          print(f'  nome = {dados[c]['Nome']}; sexo = {dados[c]['Sexo']} idade = {dados[c]['Idade']}')
print('<< ENCERRADO >>')