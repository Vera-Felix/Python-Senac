def saudacao():
    print("Bem-vindo(a) à nossa calculadora de Índice de Massa Corporal (IMC)! 💪\n")


def cadastro():
    nome = input("Qual seu nome: ").capitalize()

    while True:  # Loop para garantir que a idade seja válida
        try:
            idade = int(input("Qual sua idade: "))
            if idade <= 0 or idade > 120:
                print("Erro: Digite uma idade válida entre 1 e 120 anos.")
            else:
                break
        except ValueError:
            print("Erro: A idade deve ser um número inteiro válido!")

    atividade_fisica = input(
        "Você pratica atividade física regularmente?\nDigite [S] para Sim e [N] para Não: ").upper()

    return nome, idade, atividade_fisica


def calcular_imc():
    while True:
        try:
            peso = float(input("Digite seu peso (kg): "))
            if peso <= 0:
                print("Erro: O peso deve ser um valor positivo maior que zero.")
            else:
                break
        except ValueError:
            print("Erro: Digite um valor numérico válido para o peso.")

    while True:
        try:
            altura = float(input("Digite sua altura (m): "))
            if altura < 0.5 or altura > 2.5:
                print("Erro: Digite uma altura válida entre 0.5m e 2.5m.")
            else:
                break
        except ValueError:
            print("Erro: Digite um valor numérico válido para a altura.")

    imc = peso / (altura ** 2)
    print(f"\nSeu IMC é: {imc:.2f}")
    return imc


def classificacao(imc):
    if imc < 18.5:
        return "ABAIXO DO PESO 🥦"
    elif imc <= 24.9:
        return "PESO NORMAL ✅"
    elif imc <= 29.9:
        return "SOBREPESO ⚠️"
    elif imc <= 34.9:
        return "OBESIDADE GRAU I 🔴"
    elif imc <= 39.9:
        return "OBESIDADE GRAU II 🚨"
    else:
        return "OBESIDADE GRAU III OU MÓRBIDA ❌"


# Execução do programa
saudacao()
nome, idade, atividade_fisica = cadastro()
imc = calcular_imc()
classificacao_imc = classificacao(imc)

# Exibe a classificação
print(f"\n{nome}, de {idade} anos, sua classificação de IMC é: {
      classificacao_imc}.")