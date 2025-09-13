def compras():
    frutas = []

    while True:
        pedido = input("Digite sua fruta (ou 'sair' para finalizar): ")
        
        if pedido == "sair":
            if len(frutas) < 3:
                print("Você precisa de pelo menos 3 frutas para comprar.")
            else:
                break  # Sai do loop apenas se já houver 3 frutas
                
        else:
            frutas.append(pedido)

    # Imprime a lista de frutas
    print("\nFrutas compradas:", frutas)

# Testando a função
compras()