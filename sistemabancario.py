menu = ('''
Bem Vindo ao Banco
Quais Operações Deseja Realizar Hoje?
    (1) SAQUE
    (2) DEPÓSITO
    (3) EXTRATO
    (0) SAIR
''')
saldo = 0
LIMITE_SAQUE = 3
saque = 0
extrato = []

while True:
    print(menu)
    opcao = int(input('>>'))
    if opcao == 1:
        valor_saque = (float(input('Qual valor deseja sacar?')))
        if valor_saque > 501:
            print('O valor de saque permitido é até R$500.00')
            continue
        elif LIMITE_SAQUE == saque:
            print('Já foram efetuados os 3 saques do dia.')
            continue
        elif valor_saque < 0:
            print(f'O valor de R${valor_saque:.2f}, não é permitido.')
        elif saldo >= valor_saque:
            print(f'Saque de R${valor_saque:.2f} realizado com sucesso.')
            saldo -= valor_saque
            saque += 1
            extrato.append(f'Saque de R${valor_saque:.2f}')

        elif saldo < valor_saque:
            print(f'Insuficiência de saldo.\nSeu saldo é de R${saldo:.2f}')
        else:
            continue
    elif (opcao == 2):
        valor_deposito = float(input('Qual valor deseja depositar?'))
        if valor_deposito > 0:
            print(f'Déposito de R${valor_deposito:.2f} realizado com sucesso.')
            saldo += valor_deposito
            extrato.append(f'Depósito de R${valor_deposito:.2f}')
        elif valor_deposito < 0:
            print(f'Não é possível depositar esse valor.')
    elif (opcao == 3):
        if not extrato:
            print('Não foram feitas movimentações.')
        else:
            for movimento in extrato:
                print(movimento)
        print(f'Seu saldo é R${saldo:.2f}')
    elif (opcao == 0):
        break
    else:
        print('Operação Invalida. Tente novamente.')
        