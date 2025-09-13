# Senha do Banco

senha = 203040
tentativas = 1
 
usuario = int(input("Digite a sua senha: "))
 
while usuario != senha:
    tentativas = tentativas + 1
    print("Senha incorreta, por favor tente novamente")
    usuario = int(input("Digite a sua senha: "))
    if tentativas >= 3:
        print("Tentativas excedidas. Sistema bloqueado.")
        break
 
print("Bem-vindo ao sistema.")

menu = ["Saque", "Depósito", "Sair"]
posicao_da_opcao_na_lista = [0, 1, 2]

for contagem in posicao_da_opcao_na_lista:
    print(f"{contagem + 1}. {menu[contagem]}")