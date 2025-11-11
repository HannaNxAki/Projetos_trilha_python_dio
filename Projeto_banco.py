# Sistema de cadastro e login de contas bancárias
from random import randint

usuarios = {}

def cadastrar_usuario():
    numero_conta = gerar_numero_conta_sequencial()
    nome = input("Digite um nome de usuário para cadastrar: ")

    senha = input("Digite uma senha para o usuário: ")

    usuarios[numero_conta] = {
        "nome": nome,
        "senha": senha,
        "saldo": 0.0,
        "saques": 0,
        "limite_saques": 3
    }

    print("\n✅ Usuário cadastrado com sucesso!")
    print(f"Nome: {nome}")
    print(f"Número da conta atribuída: {numero_conta}")

    senha = input("Digite uma senha para o usuário: ")

    usuarios[numero_conta] = {
        "nome": nome,
        "senha": senha,
        "saldo": 0.0,
        "saques": 0,
        "limite_saques": 3
    }

    print("\n✅ Usuário cadastrado com sucesso!")
    print(f"Nome: {nome}")
    print(f"Número da conta atribuída: {numero_conta}")

def login_usuario():
    conta = input("Digite o número da sua conta: ")
    senha = input("Digite sua senha: ")

    if conta in usuarios and usuarios[conta]["senha"] == senha:
        print(f"\n🔓 Login bem-sucedido! Bem-vindo(a), {usuarios[conta]['nome']}!")
        menu_bancario(conta)
    else:
        print("❌ Número da conta ou senha incorretos.")

def menu_bancario(conta):
    while True:
        print("\n🏦 MENU BANCÁRIO")
        print("1. Sacar")
        print("2. Depositar")
        print("3. Verificar Saldo")
        print("4. Sair")
        escolha = input("Escolha uma opção (1-4): ")

        if escolha == '1':
            valor_saque = float(input("Digite o valor para saque: "))

            if usuarios[conta]["saques"] >= usuarios[conta]["limite_saques"]:
                print("❌ Limite diário de saques atingido.")
                continue

            if valor_saque > usuarios[conta]["saldo"]:
                print("❌ Saldo insuficiente para saque.")
            else:
                usuarios[conta]["saldo"] -= valor_saque
                usuarios[conta]["saques"] += 1
                print(f"Saque de R${valor_saque:.2f} realizado com sucesso.")

        elif escolha == '2':
            valor_deposito = float(input("Digite o valor para depósito: "))
            usuarios[conta]["saldo"] += valor_deposito
            print(f"Depósito de R${valor_deposito:.2f} realizado com sucesso.")

        elif escolha == '3':
            print(f"Seu saldo atual é: R${usuarios[conta]['saldo']:.2f}")

        elif escolha == '4':
            print("Saindo do sistema bancário.")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Programa principal
while True:
    print("\n=== MENU PRINCIPAL ===")
    print("1. Cadastrar Usuário")
    print("2. Login")
    print("3. Sair")
    escolha = input("Escolha uma opção (1-3): ")

    if escolha == '1':
        cadastrar_usuario()
    elif escolha == '2':
        login_usuario()
    elif escolha == '3':
        print("Saindo do programa.")
        break
    else:
        print("Opção inválida. Tente novamente.")
