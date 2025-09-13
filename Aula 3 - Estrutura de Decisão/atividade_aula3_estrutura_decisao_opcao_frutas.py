# Escopo:
# Escreva um programa que verifique se o usuário entra na feira, atendendo às seguintes condições:
# - Se o usuário for maior de idade, ele entra na feira.
# - Se o usuário for menor de idade:
#   - Ele entra se estiver acompanhado dos pais.
#   - Senão, ele é barrado da feira.
# Uma vez que o usuário entrou na feira, faça um programa com os seguintes requisitos:
# - Solicitar o valor que o usuário tem na carteira.
# - Mostrar as frutas disponíveis na banca:
#   - Banana (R$ 7,99/kg), Maçã (R$ 3,59/kg), Uva (R$ 12,00/kg) e Pêra (R$ 2,99/kg).
# - Permitir que o usuário escolha quais frutas ele deseja comprar, digitando os números correspondentes.
# - Perguntar quantos quilos o usuário deseja comprar de cada fruta escolhida.
# - Encerre o programa com uma das mensagens:
#   - "O usuário comprou as frutas: xxxx, xxxx e xxxx. O usuário pagou R$ xxxxx nas frutas."
#   - Caso o valor na carteira seja insuficiente, informe quanto falta para completar a compra.

# Início do programa
print("🌟 Seja bem-vinde à feira! 🌟")
nome = input("Para começarmos, digite seu nome: ").capitalize()

# Solicita a idade e valida se é negativa
idade = int(input("Digite sua idade: "))
if idade < 0:  # Verifica se a idade é negativa
    print("🚨 Idade inválida! O programa será encerrado.")
else:
    # Lista de frutas e preços por quilo
    frutas = ["Banana", "Maçã", "Uva", "Pêra"]
    precos = [7.99, 3.59, 12.00, 2.99]

    # Verificando se o usuário pode entrar na feira
    if idade >= 18:  # Se for maior de idade
        print(f"✅ {nome}, sua entrada está liberada!")
        continuar = True
    else:  # Se for menor de idade
        acompanhado = input("Você está acompanhado? Digite [S] para sim e [N] para não: ").upper()
        if acompanhado == "S":
            print(f"✅ {nome}, sua entrada foi liberada porque você está acompanhado.")
            continuar = True
        else:
            print(f"🚫 {nome}, você não pode entrar na feira.")
            print("Encerrando o programa. Volte quando atender às condições!")
            continuar = False

    # Caso a entrada seja liberada
    if continuar:
        # Solicita o valor da carteira após entrada liberada
        carteira = float(input("Quanto dinheiro você tem na carteira? R$ "))
        print("As frutas disponíveis na feira são (preços por quilo):")
        # Exibe as frutas disponíveis com emojis
        print(f'''
            1. 🍌 {frutas[0]} - R$ {precos[0]:.2f}/kg
            2. 🍎 {frutas[1]} - R$ {precos[1]:.2f}/kg
            3. 🍇 {frutas[2]} - R$ {precos[2]:.2f}/kg
            4. 🍐 {frutas[3]} - R$ {precos[3]:.2f}/kg
        ''')

        # Pergunta ao usuário quais frutas deseja comprar
        escolhas = input("Digite os números das frutas que você deseja comprar, separados por vírgula (ex: 1,3,4): ")
        # `split` divide a string em uma lista com base na vírgula
        # Por exemplo: "1, 3, 4" vira ['1', '3', '4']
        escolhas = [int(e.strip()) for e in escolhas.split(",")]
        # `strip` remove os espaços em branco ao redor de cada número
        # Por exemplo: " 3 " vira "3"

        # Calculando o total com base nas frutas escolhidas
        total = 0
        for escolha in escolhas:
            fruta = frutas[escolha - 1]  # Índice da fruta
            preco = precos[escolha - 1]  # Preço da fruta
            qtd = float(input(f"Quantos quilos de {fruta} você deseja? "))
            total += qtd * preco

        # Verificando se o usuário tem dinheiro suficiente
        if carteira >= total:
            carteira_atualizada = carteira - total
            print(f"{nome} comprou as frutas escolhidas no valor total de R$ {total:.2f}.")
            print(f"O valor restante na sua carteira é de: R$ {carteira_atualizada:.2f}.")
        else:
            print(f"🚨 Desculpe, {nome}, você não tem dinheiro suficiente para comprar essas frutas.")
            print(f"💸 Você precisa de R$ {total - carteira:.2f} a mais.")