''' Desafio:
O programa vai solicitar ao usuário o nome e a idade de várias pessoas.

Esses dados serão armazenados em uma matriz, onde cada linha contém o nome e a idade de uma pessoa.
O programa vai continuar pedindo os dados até que o usuário digite 'sair'. 
Nesse momento, ele exibe todos os dados armazenados e encerra.'''

def obter_dados():
    """Função para coletar nome e idade dos usuários"""
    matriz = []

    while True:
        nome = input("Digite o nome da pessoa (ou 'sair' para encerrar): ").strip().capitalize()
        
        if nome.lower() == "sair":
            break  # Sai do loop se o usuário digitar 'sair'
        
        idade = obter_idade()  # Chama a função para validar a idade
        
        matriz.append([nome, idade])  # Adiciona os dados à matriz

    return matriz  # Retorna a lista com os cadastros

def obter_idade():
    """Função para garantir que a idade seja um número válido e positivo"""
    while True:
        try:
            idade = int(input("Digite a idade da pessoa: "))
            if idade < 0:  # Verifica se a idade é negativa
                print("Erro: A idade não pode ser negativa. Tente novamente.")
            else:
                return idade  # Retorna a idade se for válida
        except ValueError:
            print("Erro: Por favor, digite um número válido para a idade.")  # Mensagem de erro e continua pedindo

def exibir_dados(matriz):
    """Função para exibir os dados cadastrados"""
    print("\nLista de pessoas cadastradas:")
    print("-----------------------------")
    for pessoa in matriz:
        print(f"Nome: {pessoa[0]}, Idade: {pessoa[1]}")

# Execução do programa
dados_cadastrados = obter_dados()
exibir_dados(dados_cadastrados)