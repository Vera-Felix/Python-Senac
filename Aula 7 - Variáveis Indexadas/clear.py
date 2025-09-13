# Exemplo de remoção de elementos de uma lista

# Criando a lista de frutas
frutas = ["Uva", "Maçã", "Pera"]

# Removendo um item pelo índice usando 'del'
del frutas[2]  # Remove "Pera"

# Esvaziando a lista completamente
frutas.clear()

# Imprimindo a lista vazia
print(frutas)  # Resultado esperado: []

# ---------------------------------------------
# Exemplo de adição e remoção de elementos

# Criando listas
frutas = []  # Lista vazia
frutas_velhas = ["Uva", "Banana"]  # Lista de frutas pré-definidas

# Adicionando frutas com entrada do usuário
nova_fruta = input("Digite a fruta: ")  # Primeiro input
frutas.append(nova_fruta)  # Adiciona a fruta ao final da lista

nova_fruta = input("Digite a fruta: ")  # Segundo input
frutas.insert(1, nova_fruta)  # Insere a fruta na posição 1 (segunda posição)

# Adicionando lista frutas_velhas à lista frutas
frutas.extend(frutas_velhas)  # Adiciona os itens de frutas_velhas à lista frutas

# Removendo elementos
if "Uva" in frutas:
    frutas.remove("Uva")  # Remove a primeira ocorrência de "Uva"

if len(frutas) > 1:
    frutas.pop(1)  # Remove o elemento na posição 1 (segunda posição)

if frutas:  # Verifica se a lista não está vazia antes de remover
    del frutas[0]  # Remove o primeiro elemento

# Esvaziando a lista completamente
frutas.clear()

# Imprimindo lista vazia no final
print(frutas)  # Resultado esperado: []