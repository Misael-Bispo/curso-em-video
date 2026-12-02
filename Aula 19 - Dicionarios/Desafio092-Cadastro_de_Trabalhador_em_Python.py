from datetime import date

cadastro = {}
cadastro['Nome'] = (str(input('Nome: ')))
nascimento =  (int(input('Ano de Nascimento: ')))
cadastro['Idade'] = date.today().year - nascimento
cadastro['CTPS'] = (int(input('Carteira de Trabalho (0 não tem): ')))

if cadastro['CTPS'] != 0:
    cadastro['Contratação'] = (int(input('Ano de Contratação: ')))
    cadastro['CTPS'] = (float(input('Salário: R$')))
    cadastro['Aposentadoria'] = (cadastro['Contratação'] + 35) - nascimento

print('-=' * 50)
for k, v in cadastro.items():
    print(f' - {k} tem o valor {v}')