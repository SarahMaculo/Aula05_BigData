print('''
1 - Sul
2 - Norte
3 - Leste
4 - Oeste
5 ou 6 - Nordeste
7 a 9 - Sudeste
10 - Centro-Oeste''')

opcao = int(input('Informe a opção: '))

match opcao:
    case 1:
        print('Código do produto referente à região Sul')
    case 2: 
        print('Código do produto referente à região Norte')
    case 3:
        print('Código do produto referente à região Leste')
    case 4: 
        print('Código do produto referente à região Oeste')
    case 5 | 6:
        print('Código do produto referente à região Nordeste')
    case num if 7 <= num <= 9:
        print('Código do produto referente à região Sudeste')
    case 10:
        print('Código do produto referente à região Centro-Oeste')
    case _:
        print('Produto Importado')