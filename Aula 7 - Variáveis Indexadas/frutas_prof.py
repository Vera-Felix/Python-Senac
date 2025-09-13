frutas = ["Uva", "Maçã", "Banana", "Fruta do Conde"]
i = 1
 
while i < len(frutas):
    for fruta in frutas:
        print(f"{i}. {fruta}")
        i = i + 1 # i += 1
 
# fruta foi criado no momento de declarar o 'for'.
# Cada item da lista frutas está sendo associado a variável fruta.
# i foi criado no momento de declarar o 'while'.
# A variável i contá a contagem de itens na lista frutas.