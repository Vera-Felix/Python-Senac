# Aqui eu vou criar a Função Calculadora
 
def calculadora():
 
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
 
    soma = numero1 + numero2
    subtracao = numero1 - numero2
    multiplicacao = numero1 * numero2
    divisao = numero1 / numero2
 
    operacao = input('''
        Qual operação você quer fazer?
        1. Soma
        2. Subtração
        3. Multiplicação
        4. Divisão
 
        > ''')
 
    if operacao == "1":
        print(f"Você escolheu Soma. O resultado é: {soma}")
    elif operacao == "2":
        print(f"Você escolheu Subtração. O resultado é: {subtracao}")
    elif operacao == "3":
        print(f"Você escolheu Multiplicação. O resultado é: {multiplicacao}")
    elif operacao == "4":
        print(f"Você escolheu Divisão. O resultado é: {divisao}")
    else:
        print("Você não escolheu uma operação válida.")
# Fim da função Calculadora
 
# Função Cadastro
 
def cadastro():
    nome = input("Digite o seu nome: ")
    idade = int(input("Digite a sua idade: "))
    print(f"Nome: {nome} \n Idade: {idade}")
 
# Programa
 
cadastro()
calculadora()
 
 
# Início da parte da Carteira
 
carteira = input("Digite o valor da sua carteira: ")
print(f"Sua carteira é de R$ {carteira}")
 
rendimento = input("Você deseja calcular seus rendimentos? S ou N: ").upper()
 
if rendimento == "S":
    calculadora()
else:
    print("Obrigado por usar o programa!")