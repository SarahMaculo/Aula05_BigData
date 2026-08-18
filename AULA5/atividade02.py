pont = float(input('Informe a pontuação: '))

match pont:
    case num if num < 0:
        print('Sua pontuação é negativa')
    case 0:
        print('Sua pontuação é zero.')
    case num if num > 0:
        print('Sua pontuação é positiva.')