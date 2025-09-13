print("Bem vindo ao nosso restaurante.")
nome = input("Digite seu nome: ").capitalize()
valor_conta = float(input("Digite o valor da sua conta: R$ "))
incluir_taxa = input(
    "Deseja incluir 10% de taxa de serviço? Digite [S] para Sim ou [N] para Não: ").upper()
taxa = valor_conta * 0.10

if incluir_taxa == "S":
    valor_final = valor_conta + taxa
    print(f"{nome}, o valor da sua conta é de R$ {valor_conta:.2f}, a taxa de serviço (10%) é de R$ {
          taxa:.2f} e o valor total com taxa de serviço será de R$ {valor_final:.2f}.")

elif incluir_taxa == "N":
    print(f"{nome}, o valor total da sua conta sem taxa de serviço é de R$ {
          valor_conta:.2f}")

else:
    print(
        "Opção inválida. Por favor, execute o programa novamente e escolha [S] ou [N].")

print("Obrigado por visitar o nosso restaurante! Volte sempre!")