dados = dict()
dados = {'nome':'Pedro', 'idade':25}
print(f'{dados['nome']}')
print(f'{dados['idade']}')
dados['sexo'] = 'M'
del dados['idade'] 
print(f'{dados}')