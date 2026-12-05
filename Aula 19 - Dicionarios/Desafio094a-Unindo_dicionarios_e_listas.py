pessoas = {}
dados = []
soma = media = 0

while True:
    pessoas.clear()
    pessoas['Nome'] = (str(input('Nome do Jogador: ')))
    while True:
        pessoas['Sexo'] = (str(input('Sexo: [M/F]'))).upper()[0]
        if pessoas['Sexo'] in 'MF':
            break
        print('ERRO! Pro favor, digite apenas M ou F.')
    pessoas['Idade'] = (int(input('Idade: ')))
    soma += pessoas['Idade']

    dados.append(pessoas.copy())
    
    while True:
        escolha = input('Quer continuar? [S/N] ').upper()[0]
        if escolha in 'SN':
            break
        print('ERRO! Pro favor, digite apenas S ou N.')
    if escolha == 'N':
        break

print('-=' * 50)
print(dados)
print('-=' * 50)
print(f'A) Ao todo temos {len(dados)} pessoas cadastradas.')
media = soma / len(dados)
print(f'B) A média de idade é de {media:5.2f} anos.')
print(f'C) As mulheres cadastradas foram ', end='')
for p in dados:
     if p['Sexo'] == 'F':
          print(f'{p['Nome']}', end=' ')
print(f'\nD) Lista das pessoas que estão acima da média:')
for p in dados:
    if p['Idade'] >= media:
        for k, v in p.items():
            print(f'    {k} = {v}; ', end=' ')
        print()
print('<< ENCERRADO >>')