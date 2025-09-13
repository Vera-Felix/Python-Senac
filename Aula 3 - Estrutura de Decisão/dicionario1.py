# Comprar carro na concessionária

nome = input("Qual o seu nome? ") 
print(f"olá, {nome}!\n")

carros = ["Fusca", "Brasilia", "Kombi", "BYD"]

print("Qual carro você gostaria de comprar?")
print(f'''
1. {carros[0]}
2. {carros[1]}
3. {carros[2]}
4. {carros[3]}
''')

opcao = int(input("Digite o número do carro: "))

if opcao == 1:
    print(f"Você escolheu o carro {carros[0]}.")
elif opcao == 2:
    print(f"Você escolheu o carro {carros[1]}.")
elif opcao == 3:
    print(f"Você escolheu o carro {carros[2]}.")
elif opcao == 4:
    print(f"Você escolheu o carro {carros[3]}.")
else:
    print("Opção inválida. Tente novamente.")