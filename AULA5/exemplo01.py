#Uma empresa utiliza codigos numericos para identificar os setores de seus funcionários. Crie um algoritmo que solicite um código ao usuário e informe o setor correspondente

# Considere que: 
# 1 corresponde ao marketing
# 2 ao financeiro
# 3 a 5 a adm
# 6 a 9 TI 
# 10 A 20 serviços gerais

print('''
[1] - Marketing 
[2] - Financeiro 
[3 a 5]- Administração
[6 a 9] - TI
[10 a 20] - Serviços Gerais
''')

opcao = int(input('Informe a opção: '))

match opcao:
    case 1:
        print('Marketing')
    case 2:
        print('Financeiro')
    case 3 | 4 | 5: 
        print('Administração')
    case 6 | 7 | 8 | 9:
        print('TI')
    case numero if 10 <= numero <= 20:
        print('Serviços Gerais')
    case _: #para/ todos os outros valores
        print('Código Inválido')