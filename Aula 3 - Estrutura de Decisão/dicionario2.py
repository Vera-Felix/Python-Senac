# Comprar carro na concessionária

# Solicita o nome do usuário e o valor que ele tem na carteira
nome = input("Qual o seu nome? ")
carteira = float(input("Quanto você tem na sua carteira? R$ "))
print(f"Olá, {nome}!\n")
print(f"Você tem, atualmente: R$ {carteira:.2f}")

# Define a lista de carros e seus respectivos preços
carros = ["Fusca", "Brasilia", "Kombi", "BYD"]
precos = [5000, 7000, 8000, 9000]

# Exibe as opções de carros e seus respectivos preços
print("Qual carro você gostaria de comprar?")
print(f'''
    1. {carros[0]} - R$ {precos[0]:.2f}
    2. {carros[1]} - R$ {precos[1]:.2f}
    3. {carros[2]} - R$ {precos[2]:.2f}
    4. {carros[3]} - R$ {precos[3]:.2f}
''')
opcao = int(input("Digite o número do carro: "))

# Verifica a opção escolhida pelo usuário
if opcao == 1:
    print(f"{carros[0]} custa R$ {precos[0]:.2f}. Deseja comprar [s] ou [n] ?")
    comprar = input("> ").upper()
    if comprar == "S":
        # Verifica se o usuário tem saldo suficiente
        if carteira >= precos[0]:
            carteira_atualizada = carteira - precos[0]
            print(f"Você comprou o {carros[0]}. Seu saldo atual é de R$ {carteira_atualizada:.2f}")
        else:
            print("Saldo insuficiente para essa compra.")
    else:
        print("Compra cancelada.")
elif opcao == 2:
    print(f"{carros[1]} custa R$ {precos[1]:.2f}. Deseja comprar [s] ou [n] ?")
    comprar = input("> ").upper()
    if comprar == "S":
        # Verifica se o usuário tem saldo suficiente
        if carteira >= precos[1]:
            carteira_atualizada = carteira - precos[1]
            print(f"Você comprou o {carros[1]}. Seu saldo atual é de R$ {carteira_atualizada:.2f}")
        else:
            print("Saldo insuficiente para essa compra.")
    else:
        print("Compra cancelada.")
elif opcao == 3:
    print(f"{carros[2]} custa R$ {precos[2]:.2f}. Deseja comprar [s] ou [n] ?")
    comprar = input("> ").upper()
    if comprar == "S":
        # Verifica se o usuário tem saldo suficiente
        if carteira >= precos[2]:
            carteira_atualizada = carteira - precos[2]
            print(f"Você comprou o {carros[2]}. Seu saldo atual é de R$ {carteira_atualizada:.2f}")
        else:
            print("Saldo insuficiente para essa compra.")
    else:
        print("Compra cancelada.")
elif opcao == 4:
    print(f"{carros[3]} custa R$ {precos[3]:.2f}. Deseja comprar [s] ou [n] ?")
    comprar = input("> ").upper()
    if comprar == "S":
        # Verifica se o usuário tem saldo suficiente
        if carteira >= precos[3]:
            carteira_atualizada = carteira - precos[3]
            print(f"Você comprou o {carros[3]}. Seu saldo atual é de R$ {carteira_atualizada:.2f}")
        else:
            print("Saldo insuficiente para essa compra.")
    else:
        print("Compra cancelada.")
else:
    print(f"Você não digitou um número válido")