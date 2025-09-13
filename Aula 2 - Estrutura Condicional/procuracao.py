nome = input("Digite o seu nome completo: ").upper()
cpf = input("Digite o seu CPF (apenas os 11 dígitos): ")
rg = input("Digite o seu RG (apenas os 10 dígitos): ")
endereco = input("Digite seu endereço: ").upper()

print(f"Nome Completo: {nome}")
print(f"CPF: {cpf}")
print(f"RG: {rg}")
print(f"Endereço: {endereco}")
print("Os dados acima estão corretos?")

confirma = input("Digite [S] para Sim ou [N] para Não: ").upper()

if confirma == "S":
    print(f'''Eu, {nome}, portador(a) do CPF {cpf} e do RG {rg}, residente no endereço {endereco},
permito que a pessoa portadora deste documento responda por mim.''')

elif confirma == "N":
    print("Os dados estão incorretos, por favor, execute o programa novamente.")

else:
    print("Opção inválida: digite [S] para Sim ou [N] para Não.")
