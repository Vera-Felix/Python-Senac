import time  

# Mensagem inicial
print("\n🚀 Bem-vindo(a) ao sistema da cafeteria Estrela do Bairro! ☕")
time.sleep(1)
nome = input("Para começar, digite seu nome: ").capitalize()
print(f"\nOlá, {nome}! Vamos escolher seu café. 😊")
time.sleep(1.5)

# Lista de produtos
def produtos():
    lista = [
        {"nome": "Café Expresso", "preco": 2.50},
        {"nome": "Café com Leite", "preco": 3.00},
        {"nome": "Capuccino", "preco": 3.50}
    ]
    
    print("\n📋 Lista de produtos disponíveis:")
    for i, produto in enumerate(lista, start=1):
        print(f"{i}. {produto['nome']} - R${produto['preco']:.2f}")
    
    return lista

# Escolha do produto por número
def escolha_produto(lista_produtos):
    while True:
        try:
            numero_produto = int(input("\n🔢 Digite o número do produto desejado: "))
            if 1 <= numero_produto <= len(lista_produtos):
                produto_escolhido = lista_produtos[numero_produto - 1]
                print(f"\n✅ Você escolheu: {produto_escolhido['nome']} - R${produto_escolhido['preco']:.2f}")
                return produto_escolhido
            else:
                print("⚠️ Número inválido. Escolha um número da lista.")
        except ValueError:
            print("⚠️ Entrada inválida. Digite um número correspondente ao produto.")

# Confirmação do pedido
def confirmar_pedido(lista_produtos, produto_escolhido):
    while True:
        print("\n🔹 CONFIRMAÇÃO DO PEDIDO 🔹")
        print(f"Produto escolhido: {produto_escolhido['nome']} - R${produto_escolhido['preco']:.2f}")
        print("Digite 'S' para CONFIRMAR ou 'N' para CANCELAR e escolher outro produto.")

        confirmacao = input("\n👉 Sua escolha: ").upper()
        
        if confirmacao == "S":
            print("\n✅ Pedido confirmado! Processando pagamento...")
            return produto_escolhido
        elif confirmacao == "N":
            print("\n🔄 Pedido cancelado. Exibindo novamente a lista de produtos...")
            time.sleep(2)
            lista_produtos = produtos()  # Exibe novamente a lista de produtos
            novo_produto = escolha_produto(lista_produtos)  # Permite nova escolha
            return confirmar_pedido(lista_produtos, novo_produto)  # Pergunta novamente se deseja confirmar
        else:
            print("\n⚠️ Entrada inválida! Digite apenas 'S' para confirmar ou 'N' para cancelar.")

# Menu de formas de pagamento
def menu_pagamento():
    print("\n💳 Formas de pagamento disponíveis:")
    print("1. Dinheiro")
    print("2. Cartão de Crédito")
    print("3. Cartão de Débito")
    print("4. Pix")

# Pagamento do produto
def pagamento(produto_escolhido):
    while True:
        try:
            forma_pagamento = int(input("\n💰 Escolha a forma de pagamento (digite o número correspondente): "))
            if forma_pagamento == 1:
                # Pagamento em dinheiro
                while True:
                    try:
                        valor_inserido = float(input(f"\n💵 Insira o dinheiro para pagar R${produto_escolhido['preco']:.2f}: R$ "))
                        if valor_inserido >= produto_escolhido['preco']:
                            troco = valor_inserido - produto_escolhido['preco']
                            print(f"\n💰 Pagamento recebido! Seu troco é R${troco:.2f}. Obrigado por sua compra, {nome}!")
                            break
                        else:
                            print("\n❌ Valor insuficiente. Insira um valor maior ou igual ao preço do café.")
                    except ValueError:
                        print("\n⚠️ Entrada inválida. Digite um valor numérico.")
                break
            elif forma_pagamento in [2, 3]:  # Cartão de Crédito ou Débito
                input("\n💳 Insira o cartão e pressione ENTER...")
                senha = input("🔒 Digite a senha do cartão: ")
                if senha == "1234":  # Simulando senha correta
                    print(f"\n✅ Pagamento aprovado! Obrigado por sua compra, {nome}!")
                    break
                else:
                    print("\n❌ Senha incorreta. Tente novamente.")
            elif forma_pagamento == 4: # Pix
                print(f"\n📱 Você escolheu pagar com Pix. Chave Pix: 12345678900. Obrigado por sua compra, {nome}!")
                break
            else:
                print("\n⚠️ Opção inválida. Tente novamente.")
        except ValueError:
            print("\n⚠️ Entrada inválida. Digite um número entre 1 e 4.")

# Executando o sistema
lista_produtos = produtos()
produto_escolhido = escolha_produto(lista_produtos)
produto_escolhido = confirmar_pedido(lista_produtos, produto_escolhido)
menu_pagamento()
pagamento(produto_escolhido)