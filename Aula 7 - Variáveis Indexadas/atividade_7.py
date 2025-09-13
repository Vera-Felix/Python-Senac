import time  # Importando a biblioteca para pausas

# Aula 7: Variáveis Indexadas (Lista de Compras)

def saudacao():
    """Exibe uma saudação e captura o nome do usuário."""
    print("Bem-vindo(a) ao Mercado Estrela do Bairro!")
    time.sleep(1)
    nome = input("Para começar, digite seu nome: ").capitalize()
    print(f"Olá, {nome}! Vamos criar sua lista de compras.")
    time.sleep(1.5)
    return nome

# Lista vazia para armazenar os itens
lista_compras = []

def adicionar_item():
    """Adiciona itens à lista de compras, verificando duplicatas."""
    while True:
        item = input("Digite o item que deseja comprar (ou 'sair' para voltar ao menu): ").strip().capitalize()
        
        if item.lower() == "sair":  # Mantemos a verificação em minúsculas para evitar erro
            break

        if item in lista_compras:
            print(f"⚠️ '{item}' já está na lista! Tente adicionar outro item.")
        else:
            lista_compras.append(item)
            print(f"✅ '{item}' foi adicionado à sua lista.")
        
        time.sleep(1)

def remover_item():
    """Remove itens da lista de compras."""
    while True:
        item = input("Digite o item que deseja remover (ou 'sair' para voltar ao menu): ").strip().capitalize()
        
        if item.lower() == "sair":
            break
        
        if item in lista_compras:
            lista_compras.remove(item)
            print(f"❌ '{item}' foi removido da lista.")
        else:
            print("⚠️ Item não encontrado na lista.")
        
        time.sleep(1)

def exibir_lista():
    """Exibe todos os itens da lista de compras."""
    if not lista_compras:
        print("🛒 Sua lista de compras está vazia.")
    else:
        print("\n📌 Itens na sua lista de compras:")
        for i, item in enumerate(lista_compras, 1):
            print(f"{i}. {item}")
    time.sleep(2)

def quantidade_total():
    """Exibe a quantidade total de itens na lista."""
    total = len(lista_compras)
    print(f"\n📊 Quantidade total de itens na lista: {total}")
    time.sleep(2)

# Criando o menu interativo
def menu():
    """Menu principal para interagir com a lista de compras."""
    while True:
        print("\n📌 MENU - LISTA DE COMPRAS")
        print("1. Adicionar item")
        print("2. Remover item")
        print("3. Exibir lista")
        print("4. Exibir quantidade total de itens")
        print("5. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_item()
        elif opcao == "2":
            remover_item()
        elif opcao == "3":
            exibir_lista()
        elif opcao == "4":
            quantidade_total()
        elif opcao == "5":
            print("🛍️ Obrigado por usar o Mercado Estrela do Bairro! Volte sempre.")
            time.sleep(2)
            break
        else:
            print("⚠️ Opção inválida. Tente novamente.")
            time.sleep(1)

# Executando o programa
nome_usuario = saudacao()
menu()

# Obrigado por usar o Mercado Estrela do Bairro!
print("\n🛍️ Obrigado por usar o Mercado Estrela do Bairro! Volte sempre.")