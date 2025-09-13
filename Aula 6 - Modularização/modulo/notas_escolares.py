def saudacao():
    """Solicita o nome e a matrícula do aluno e exibe uma mensagem de boas-vindas."""
    nome = input("Para começarmos, digite seu nome completo: ").title()
    matricula = input("Digite seu número de matrícula: al-").strip()
    print(f"\n🌟 Seja bem-vinde, {nome}! Sua matrícula é: al-{matricula}. 🌟")  
    return nome, matricula

def registrar_notas():
    """Solicita as três notas do aluno e retorna uma tupla com os valores."""
    try:
        n1 = float(input("Digite a primeira nota: "))
        n2 = float(input("Digite a segunda nota: "))
        n3 = float(input("Digite a terceira nota: "))
        return n1, n2, n3  # Retorna as notas como tupla
    except ValueError:
        print("⚠️ Erro! Digite valores numéricos válidos.")
        return registrar_notas()  # Chama novamente a função em caso de erro

def calcular_media(n1, n2, n3):
    """Calcula e retorna a média das três notas."""
    return (n1 + n2 + n3) / 3  # Retorna a média como float

def classificacao(media):
    """Classifica o aluno de acordo com a média."""
    if media >= 7:
        return "Aprovado", media
    elif 4 <= media < 7:
        return "Recuperação", media
    else:
        return "Reprovado", media

def recuperacao(media):
    """Solicita a nota da recuperação, recalcula a média e retorna o status final."""
    nota_necessaria = (7 * 2) - media  # Cálculo correto da nota necessária
    print(f"\n⚠️ Você está em recuperação! Precisa tirar pelo menos {nota_necessaria:.2f} para ser aprovado.")

    try:
        n4 = float(input("Digite a nota da recuperação: "))
        nova_media = (media + n4) / 2

        if nova_media >= 7:
            return "Aprovado na recuperação", nova_media
        else:
            return "Reprovado", nova_media
    except ValueError:
        print("⚠️ Erro! Digite um valor numérico válido.")
        return recuperacao(media)  # Chama novamente a função em caso de erro

def menu():
    """Exibe o menu de opções."""
    print("\n📌 Menu:")
    print("1️⃣ - Registrar notas")
    print("2️⃣ - Calcular média")
    print("3️⃣ - Verificar situação")
    print("4️⃣ - Realizar recuperação")
    print("5️⃣ - Sair")

def fim():
    """Exibe mensagem de encerramento do programa."""
    print("\n🔚 Encerrando o programa. Até logo! 👋")