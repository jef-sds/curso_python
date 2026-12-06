""" Calculadora com while """

while True:
    nunero1 = input('Digite o primeiro número: ')
    numero2 = input('Digite o segundo número: ')
    operador = input('Digite o operador (+, -, *, /): ')

    numeros_validados = None
    numero1_float = 0
    numero2_float = 0

    try:
        numero1_float = float(nunero1)
        numero2_float = float(numero2)
        numeros_validados = True
    except:
        numeros_validados = None

    if numeros_validados is None:
        print('Você digitou um número inválido. Tente novamente.')
        continue
       
    operadores_validos = '+-*/'

    if operador not in operadores_validos:
        print('Operador inválido. Tente novamente.')
        continue

    if len(operador) > 1:
        print('Você digitou mais de um operador. Tente novamente.')
        continue

    print('Calculando...')
    if operador == '+':
        print(numero1_float + numero2_float)
    elif operador == '-':
        print(numero1_float - numero2_float)
    elif operador == '*':
        print(numero1_float * numero2_float)
    elif operador == '/':
        print(numero1_float / numero2_float)
    else:
        print('Operador inválido. Tente novamente.')

    sair = input('Deseja sair? (s/n): ').lower().startswith('s')

    if sair is True:
        break