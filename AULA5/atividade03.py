valor = float(input('Informe o valor do ingresso: '))

# match valor:
#     case n if n <= 99:
#         print('O valor está classificado como Venda Pequena.')
#     case n if n <= 499: 
#         print('O valor está classificado como Venda Média, disponibilizando a venda inclusiva.')
#     case n if n >= 500:
#         print('O valor está classificado como Venda Grande, disponibilizando a venda exclusiva.')

if valor <= 99:
    print('O valor está classificado como Venda Pequena.')
elif valor <= 499:
    print('O valor está classificado como Venda Média, disponibilizando a venda inclusiva.')
else:
    print('O valor está classificado como Venda Grande, disponibilizando a venda exclusiva.')