# lists (Array)
frutas = ["Banana", "Macã", "Uva", "Pêra", "Abacaxi", "Laranja"]

print(f"Eu gosto de comer {frutas[2]}")

# adição (append):
frutas = []
fruta = input("Digite uma fruta: ")
frutas.append(fruta)

print(frutas)

# trocar itens:
frutas = ["Banana", "Macã", "Uva", "Pêra", "Abacaxi", "Laranja"]
frutas[1] = "Abacate"
print(frutas)

# adição de itens com insert: coloca um item na lista na posição desejada
frutas = ["Banana", "Macã", "Uva", "Pêra", "Abacaxi", "Laranja"]
frutas.insert(1, "Abacate")
print(frutas)

# adição (append): coloca um item no final da lista
frutas = ["Banana", "Macã", "Uva", "Pêra", "Abacaxi", "Laranja"]
fruta = input("Digite uma fruta: ")
frutas.append(fruta)
print(frutas)

# remoção de itens com pop: remove um item da lista na posição desejada. Se não for especificado, ele remove o ultimo
frutas = ["Banana", "Macã", "Uva", "Pêra", "Abacaxi", "Laranja"]
frutas.pop(1)
print(frutas)

# remoção (remove): remove um item da lista
frutas = ["Banana", "Macã", "Uva", "Pêra", "Abacaxi", "Laranja"]
fruta = input("Digite uma fruta: ")
frutas.remove("Abacaxi")
print(frutas)

# print array em ordem alfabética:
frutas = ["Banana", "Macã", "Uva", "Pêra", "Abacaxi", "Laranja"]
frutas.sort()
print(frutas)