def compras():
    frutas = []

    # Garante que o usuário digite pelo menos 3 frutas antes de sair
    while len(frutas) < 3:
        pedido = input("Digite sua fruta (ou 'sair' para finalizar): ")
        if pedido == "sair":
            print("Você precisa de pelo menos 3 frutas para comprar.")
        else:
            frutas.append(pedido)

    # Permite que o usuário continue adicionando frutas ou saia
    while True:
        pedido = input("Digite sua fruta (ou 'sair' para finalizar): ")
        if pedido == "sair":
            break  # Sai do loop
        frutas.append(pedido)

    # Imprime a lista de frutas
    print("\nFrutas compradas:", frutas)

# Testando a função
compras()