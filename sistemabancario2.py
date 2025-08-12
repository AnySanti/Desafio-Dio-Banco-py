import re
#regras saque
LIMITE_SAQUE = 3
saques_realizados = 0
limite_valor = 500
valor_saque = ""
#regras deposito
valor_deposito = ""
#regras gerais
saldo = 0
extrato = []
todos_usuarios= []
num_conta_corrente = 0
num_agencia = "0001"

#funções 
def cadastro_usuario():
    print("Vamos fazer a sua conta conosco.")
    numero_cpf = (input('CPF(Somente Números): '))
    numero_cpf = re.sub(r'\D','',numero_cpf)
    for usuario in todos_usuarios:
        if usuario["CPF"] == numero_cpf:
            print('CPF já cadastrado.')
    else:
        nome = input('Nome completo: ')
        data_de_nascimento = input('Data de Nascimento: ')  
        endereço = input('Endereço(rua, n° - bairro - cidade/estado): ')
        usuario = {
            "Nome" : nome, 
            "CPF" : numero_cpf, 
            "Nascimento" : data_de_nascimento, 
            "Endereço":endereço}
        usuario = conta_corrente(usuario)
        todos_usuarios.append(usuario)
        return usuario

def conta_corrente(usuario):
    global num_conta_corrente
    num_conta_corrente += 1
    usuario ["Agência"] = num_agencia
    usuario ["Conta Corrente"] = num_conta_corrente 
    print(f"Conta criada: Agência {usuario['Agência']} - Conta {usuario['Conta Corrente']}")
    return usuario

def login_cliente():
    CPF_ = (input('''Vamos fazer o login. \nDigite aqui seu CPF: '''))
    CPF_ = re.sub(r'\D', '', CPF_)
    for usuario in todos_usuarios:
        if usuario["CPF"] == CPF_:
            print('Usuário econtrado!')
            print(usuario)
            return usuario
    else:
        print('CPF não encontrado.')
        return cadastro_usuario()

def saque(*,saldo, valor_saque, extrato, limite_valor, saques_realizados, LIMITE_SAQUE):
    valor_saque = (float(input('Qual valor deseja sacar?')))
    if valor_saque > limite_valor:
        print('O valor de saque permitido é até R$500.00')          
    elif LIMITE_SAQUE == saques_realizados:
        print('Já foram efetuados os 3 saques do dia.') 
    elif valor_saque <= 0:
        print(f'O valor de R${valor_saque:.2f}, não é permitido.')
    elif saldo >= valor_saque:
        print(f'Saque de R${valor_saque:.2f} realizado com sucesso.')
        saldo -= valor_saque
        saques_realizados += 1
        extrato.append(f'Saque de R${valor_saque:.2f}')
    elif saldo < valor_saque:
        print(f'Insuficiência de saldo.\nSeu saldo é de R${saldo:.2f}')
    return saldo, saques_realizados, extrato

def deposito(saldo, valor_deposito, extrato, /):
    valor_deposito = float(input('Qual valor deseja depositar?'))
    if valor_deposito > 0:
        print(f'Déposito de R${valor_deposito:.2f} realizado com sucesso.')
        saldo += valor_deposito
        extrato.append(f'Depósito de R${valor_deposito:.2f}')
    elif valor_deposito <= 0:
        print(f'Não é possível depositar esse valor.')

def extrato_função(saldo,/,*,extrato):
    print(f"\nAgência: {usuario_logado['Agência']}  Conta: {usuario_logado['Conta Corrente']}")
    print(f"Titular: {usuario_logado['Nome']}")
    print("Movimentações:")
    if not extrato:
        print('Não foram feitas movimentações.')
    else:
        for movimento in extrato:
            print(movimento)
    print(f'Seu saldo é R${saldo:.2f}')
    return extrato

#codigo
menu_cadastro = ('''
Bem Vindo ao Any Bank!!
Você já é noso cliete?
    (1) Sim
    (2) Não            
''')
menu_principal = ('''
AnyBank
Quais Operações Deseja Realizar Hoje?
    (1) SAQUE
    (2) DEPÓSITO
    (3) EXTRATO
    (0) SAIR
''')
while True:
    print(menu_cadastro)
    opção_1 = int(input('>>'))
    usuario_logado = None
    if opção_1 == 1:
        usuario_logado = login_cliente()
    elif opção_1 == 2:
        usuario_logado = cadastro_usuario()
        login_cliente()
    else:
        print('Opção Inválida.')
    if usuario_logado:
        while True:
            print(menu_principal)
            opcao = int(input('>>'))
            if opcao == 1:
                saque(saldo=saldo, valor_saque= valor_saque , extrato=extrato, limite_valor=limite_valor, saques_realizados=saques_realizados, LIMITE_SAQUE=LIMITE_SAQUE)
            elif (opcao == 2):
                deposito(saldo, valor_deposito, extrato)
            elif (opcao == 3):
                extrato_função(saldo, extrato=extrato)
            elif (opcao == 0):
                login_cliente()
            else:
                print('Operação Invalida. Tente novamente.')