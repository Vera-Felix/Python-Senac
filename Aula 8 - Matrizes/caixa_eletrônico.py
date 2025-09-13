import time  # Importando a biblioteca para adicionar pausas

print("Bem-vindo ao Caixa Eletrônico do Banco Estrela do Bairro!")


def cadastro_senha():  # Função para cadastrar o nome, a senha e definir saldo inicial
    print("\n🔑 CADASTRO 🔑")
    time.sleep(1)
    nome_cadastro = input("Digite seu nome: ").capitalize()
    senha_cadastro = input("Digite sua senha até 6 dígitos: ")
    senha_confirmacao = input("Confirme sua senha: ")

    while senha_cadastro != senha_confirmacao:
        print("❌ Senhas diferentes. Por favor, tente novamente.")
        time.sleep(1)
        senha_cadastro = input("Digite sua senha até 6 dígitos: ")
        senha_confirmacao = input("Confirme sua senha: ")

    # Usuário define o saldo inicial
    while True:
        try:
            saldo = float(input("Digite seu saldo inicial: R$ "))
            if saldo < 0:
                print("⚠️ O saldo inicial não pode ser negativo. Tente novamente.")
                time.sleep(1)
            else:
                break
        except ValueError:
            print("❌ Entrada inválida. Digite um valor numérico.")
            time.sleep(1)

    print(f"✅ Cadastro realizado com sucesso! Bem-vindo(a), {nome_cadastro}!")
    print(f"💰 Seu saldo inicial é de R$ {saldo:.2f}")
    time.sleep(1.5)
    # Retorna nome, senha e saldo inicial
    return nome_cadastro, senha_cadastro, saldo


# Função para autenticar o usuário com limite de 3 tentativas
def login(nome_cadastro, senha_cadastro):
    tentativas = 3

    while tentativas > 0:
        print("\n🔑 LOGIN 🔑")
        time.sleep(1)
        nome = input("Digite seu nome: ").capitalize()
        senha = input("Digite sua senha cadastrada: ")

        if nome == nome_cadastro and senha == senha_cadastro:
            print("✅ Login bem-sucedido! Bem-vindo(a),", nome_cadastro)
            time.sleep(1.5)
            return True

        tentativas = tentativas - 1  # tentativas -= 1
        print(
            f"⛔ Nome ou senha incorretos. Tentativas restantes: {tentativas}")
        time.sleep(1)

    print("🚫 Conta bloqueada por excesso de tentativas.")
    time.sleep(2)
    return False


def menu():  # Exibe o menu de opções do ATM
    print("\n💰 MENU PRINCIPAL 💰")
    print("-" * 20)
    time.sleep(1)
    print("1. Saque")
    print("2. Depósito")
    print("3. Extrato")
    print("4. Empréstimo")
    print("5. Sair")
    return input("Digite a opção desejada: ")


def saque(saldo):  # Função para realizar saques
    print("\n💰 SAQUE 💰")
    print("-" * 20)
    time.sleep(1)
    print(f"Saldo atual: R$ {saldo:.2f}")

    valor_saque = float(input("Digite o valor do saque: R$ "))

    if valor_saque > saldo:
        print("❌ Saldo insuficiente! Tente um valor menor.")
        time.sleep(1)
        return saldo
    elif valor_saque <= 0:
        print("⚠️ O valor do saque deve ser maior que zero.")
        time.sleep(1)
        return saldo

    saldo = saldo - valor_saque  # saldo -= valor_saque
    print(f"✅ Saque de R$ {valor_saque:.2f} realizado com sucesso!")
    print(f"💰 Saldo atualizado: R$ {saldo:.2f}")
    time.sleep(2)

    return saldo


def deposito(saldo):  # Função para realizar depósitos
    print("\n💰 DEPÓSITO 💰")
    print("-" * 20)
    time.sleep(1)

    valor_deposito = float(input("Digite o valor do depósito: R$ "))

    if valor_deposito <= 0:
        print("⚠️ O valor do depósito deve ser maior que zero.")
        time.sleep(1)
        return saldo

    saldo = saldo + valor_deposito  # saldo += valor_deposito
    print(f"✅ Depósito de R$ {valor_deposito:.2f} realizado com sucesso!")
    print(f"💰 Saldo atualizado: R$ {saldo:.2f}")
    time.sleep(2)

    return saldo


def extrato(saldo):  # Função para exibir o saldo atualizado
    print("\n📜 EXTRATO 📜")
    print("-" * 20)
    time.sleep(1)
    print(f"💰 Saldo atual: R$ {saldo:.2f}")
    time.sleep(2)


def emprestimo(saldo):  # Função para verificar e conceder empréstimo baseado no saldo
    print("\n🏦 EMPRÉSTIMO 🏦")
    print("-" * 20)
    time.sleep(1)
    print(f"Saldo atual: R$ {saldo:.2f}")

    if 800 <= saldo <= 1000:
        emprestimo_valor = saldo * 0.10
    elif 1000.01 <= saldo <= 2000:
        emprestimo_valor = saldo * 0.30
    elif 2000.01 <= saldo <= 4000:
        emprestimo_valor = saldo * 0.50
    elif saldo > 4000:
        emprestimo_valor = saldo * 1.00
    else:
        emprestimo_valor = 0

    if emprestimo_valor > 0:
        print(
            f"✅ Você tem direito a um empréstimo de R$ {emprestimo_valor:.2f}.")
        aceitar = input("Deseja aceitar o empréstimo? (S/N): ").strip().lower()
        if aceitar == "s":
            saldo = saldo + emprestimo_valor  # saldo += emprestimo_valor
            print(f"🏦 Empréstimo concedido! Novo saldo: R$ {saldo:.2f}")
        else:
            print("❌ Empréstimo recusado.")
    else:
        print("❌ Você não tem direito a um empréstimo no momento.")

    time.sleep(2)
    return saldo


def sair():
    print("🚪 Saindo do sistema. Até mais!")
    time.sleep(2)


def main():  # Função principal do programa
    # Usuário define seu saldo inicial
    nome_cadastro, senha_cadastro, saldo = cadastro_senha()

    if login(nome_cadastro, senha_cadastro):  # Verifica se o login foi bem-sucedido
        while True:
            opcao = menu()

            if opcao == "1":
                saldo = saque(saldo)
            elif opcao == "2":
                saldo = deposito(saldo)
            elif opcao == "3":
                extrato(saldo)
            elif opcao == "4":
                saldo = emprestimo(saldo)
            elif opcao == "5":
                sair()
                break
            else:
                print("⚠️ Opção inválida. Tente novamente.")
                time.sleep(1)


# 📌 CHAMANDO A FUNÇÃO PRINCIPAL
main()