print("Bem vindo ao nosso restaurante.")
nome = input("Digite seu nome: ").capitalize()
valor_conta = float(input("Digite o valor da sua conta: R$ "))
taxa = valor_conta * 0.10

# Loop para validar a entrada
while True:
    incluir_taxa = input(
        "Deseja incluir 10% de taxa de serviço? Digite [S] para Sim ou [N] para Não: ").upper()

    if incluir_taxa == "S":
        valor_final = valor_conta + taxa
        print(f"{nome}, o valor da sua conta é: R$ {valor_conta:.2f}")
        print(f"A taxa de serviço (10%): R$ {taxa:.2f}")
        print(f"E o valor total com taxa de serviço: R$ {valor_final:.2f}")
        break  # Sai do loop quando a resposta é válida e a conta foi exibida
    elif incluir_taxa == "N":
        print(f"{nome}, o valor total sem taxa de serviço é: R$ {valor_conta:.2f}")
        break  # Sai do loop quando a resposta é válida e a conta foi exibida
    else:
        # Mantém o loop se a entrada for inválida
        print(
            "Opção inválida. Por favor, digite [S] para Sim ou [N] para Não.")

print("Obrigado por visitar o nosso restaurante! Volte sempre!")
