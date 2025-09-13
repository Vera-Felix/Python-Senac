''' Desafio:
O programa vai solicitar ao usuário o nome e a idade de várias pessoas.

Esses dados serão armazenados em uma matriz, onde cada linha contém o nome e a idade de uma pessoa.
O programa vai continuar pedindo os dados até que o usuário digite 'sair'. 
Nesse momento, ele exibe todos os dados armazenados e encerra.'''

matriz = []

while True:
    nome = input("Digite o nome da pessoa (ou 'sair' para encerrar): ").strip().capitalize()
    
    if nome.lower() == "sair":
        break  # Sai do loop se o usuário digitar 'sair'

    try:
        idade = int(input("Digite a idade da pessoa: "))
        if idade < 0:
            print("Erro: A idade não pode ser negativa. Tente novamente.")
            continue  # Volta ao início do loop sem adicionar a entrada inválida
    except ValueError:
        print("Erro: Por favor, digite um número válido para a idade.")
        continue  # Volta para o início do loop caso a entrada seja inválida

    matriz.append([nome, idade])  # Adiciona apenas idades válidas

print("\nLista de pessoas cadastradas:")
print("-----------------------------")
for pessoa in matriz:
    print(f"Nome: {pessoa[0]}, Idade: {pessoa[1]}")

print("\nPrograma encerrado.")