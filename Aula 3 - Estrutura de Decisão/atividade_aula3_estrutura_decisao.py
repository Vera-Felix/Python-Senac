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
        # O vendedor cita apenas as frutas das prateleiras 0, 1 e 3, com emojis
        print(f'''
            1. 🍌 {frutas[0]} - R$ {precos[0]:.2f}/kg
            2. 🍎 {frutas[1]} - R$ {precos[1]:.2f}/kg
            4. 🍐 {frutas[3]} - R$ {precos[3]:.2f}/kg
        ''')

        # Pergunta ao usuário quantos quilos ele quer de cada fruta citada
        qtd_banana = float(input(f"Quantos quilos de {frutas[0]} você deseja? "))
        qtd_maca = float(input(f"Quantos quilos de {frutas[1]} você deseja? "))
        qtd_pera = float(input(f"Quantos quilos de {frutas[3]} você deseja? "))

        # Calculando o total baseado nos quilos escolhidos
        total = (qtd_banana * precos[0]) + (qtd_maca * precos[1]) + (qtd_pera * precos[3])

        # Verificando se o usuário tem dinheiro suficiente
        if carteira >= total:
            carteira_atualizada = carteira - total
            # Mensagem final
            print(f"{nome} comprou as frutas:")
            print(f"  - {qtd_banana:.2f} kg de {frutas[0]}")
            print(f"  - {qtd_maca:.2f} kg de {frutas[1]}")
            print(f"  - {qtd_pera:.2f} kg de {frutas[3]}")
            print(f"O valor total foi de R$ {total:.2f}.")
            print(f"O valor restante na sua carteira é de: R$ {carteira_atualizada:.2f}.")
        else:
            print(f"🚨 Desculpe, {nome}, você não tem dinheiro suficiente para comprar essas frutas.")
            print(f"💸 Você precisa de R$ {total - carteira:.2f} a mais.")