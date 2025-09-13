# Crie um programa que calcule o valor total de compras.
# O usuário deve informar o preço de cada item.
# Ao digitar "0", o programa exibe o valor total e a quantidade de itens comprados.

# Lista de produtos
produtos = [
    {"nome": "Arroz 5kg", "preco": 20.50},
    {"nome": "Feijão 1kg", "preco": 8.90},
    {"nome": "Macarrão 500g", "preco": 4.50},
    {"nome": "Detergente 500ml", "preco": 2.30},
    {"nome": "Sabão em Pó 1kg", "preco": 12.80},
    {"nome": "Papel Higiênico 12un", "preco": 15.00},
    {"nome": "Shampoo 400ml", "preco": 18.75},
]

# Carrinho de compras
carrinho = []
quantidades = []  # Lista para armazenar as quantidades

# Saudação inicial
print("Bem-vindo(a) ao mercado Estrela do Bairro!")
nome = input("Para começarmos, digite seu nome: ").capitalize()

# Mostrar a lista de produtos
print("\nLista de produtos disponíveis:")
contador = 1  # Contador manual
for produto in produtos:
    print(f"{contador}. {produto['nome']} - R${produto['preco']:.2f}")
    contador += 1

# Variável de controle para o loop
continuar = "S"
# Número de produtos na lista (ajustado manualmente)
numero_maximo_produtos = 7

while continuar == "S":
    # Perguntar qual produto o usuário quer adicionar
    numero_produto = int(input(
        "\nDigite o número do produto que deseja adicionar ao carrinho (ou 0 para finalizar): "))

    if numero_produto == 0:  # Finalizar o loop
        continuar = "N"

    elif 1 <= numero_produto <= numero_maximo_produtos:  # Verificar se o número é válido
        # Identificar o produto escolhido
        produto_escolhido = produtos[numero_produto - 1]

        quantidade = int(input(f"Quantas unidades de {
                         produto_escolhido['nome']} você deseja? "))
        if quantidade > 0:
            # Adicionar o produto ao carrinho
            carrinho.append(produto_escolhido)
            # Adicionar a quantidade correspondente
            quantidades.append(quantidade)
            print(f"{quantidade} unidade(s) de {
                  produto_escolhido['nome']} adicionada(s) ao carrinho.")
        else:
            print("Quantidade inválida. Tente novamente.")
    else:
        print("Número inválido. Escolha um número da lista.")

# Resumo das compras
print("\nResumo da sua compra:")
if carrinho:  # Verifica se o carrinho não está vazio
    total = 0
    indice = 0  # Índice manual para percorrer os itens
    for produto in carrinho:
        quantidade = quantidades[indice]  # Acessa a quantidade correspondente
        subtotal = produto["preco"] * quantidade  # Calcula o subtotal
        total += subtotal  # Soma ao total geral
        print(f"{quantidade} x {produto['nome']} - Total: R$ {subtotal:.2f}")
        indice += 1  # Incrementa o índice manualmente
    print(f"\n{nome} o valor total da compra é: R$ {total:.2f}")
else:
    print(f"{nome} Você não adicionou nenhum produto ao carrinho.")

# Fechar compra
fechar = input(f"\nVocê deseja fechar a compra? [S/N]: ").upper()
if fechar == "S":
    print("\nFormas de pagamento disponíveis:")
    print("1. Pix")
    print("2. Cartão de Débito")
    print("3. Cartão de Crédito")

# Escolher forma de pagamento
    forma_pagamento = int(
        input("\nEscolha a forma de pagamento (digite o número correspondente): "))
    if forma_pagamento == 1:
        print(f"\nVocê escolheu pagar via Pix. Chave Pix: 12345678900. Obrigado por sua compra, {
              nome}!")
    elif forma_pagamento == 2:
        print(
            f"\nVocê escolheu pagar com Cartão de Débito. Obrigado por sua compra!")
    elif forma_pagamento == 3:
        print(f"\nVocê escolheu pagar com Cartão de Crédito. Obrigado por sua compra!")
    else:
        print("\nOpção inválida. Pagamento não concluído.")
else:
    print(f"\nCompra não finalizada. Obrigado por visitar o Mercado Estrela do Bairro")
