 # Uma loja oferece diferentes descontos de acordo com a forma de pagamento escolhida.
# Crie um algoritmo que solicite o valor da compra,
# apresente as opções de pagamento e permita que o cliente escolha uma delas. 
# Considere que:
# Pix: 12%
# Débito: 8%
# Crédito: 5%
# Dinheir: 15%
# Ao final Informe o valor original da compra, o desconto e o valor final. Informe caso o valor seja inválido. 

valor = float(input('Valor da venda: '))
print('''
FORMA DE PAGAMENTO
[1] - PIX (12% de desconto);
[2] - DÉBITO (8% de desconto);
[3]- CRÉDITO (5% de desconto);
[4] - DINHEIRO (15% de desconto);
''')

desconto = 0
# # operacao = True
opcao = int(input('Informe a opção: '))

match opcao:
    case 1:
        print('|_|_|_| PIX |_|_|_|')
        desconto = valor * 0.12
    case 2:
        print('|_|_|_| DÉBITO |_|_|_|')
        desconto = valor * 0.08
    case 3:
        print('|_|_|_| CRÉDITO |_|_|_|')
        desconto = valor * 0.05
    case 4:
        print('|_|_|_| DINHEIRO |_|_|_|')
        desconto = valor * 0.15
    case _:
        print('INVÁLIDO')
        # # operacao = False

# if desconto != 0:
# # if operacao == True:
if opcao in [1, 2, 3, 4]: # Se opção estiver na lista...
    print(f'Valor da compra R${valor:.2f}')
    print(f'Valor do desconto R${desconto:.2f}')
    print(f'Total a pagar R${valor - desconto:.2f}')
else:
    print('Escolha uma das opções anteriores.')

