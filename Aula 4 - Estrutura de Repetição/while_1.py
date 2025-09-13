senha = 203040
tentativas = 1

usuario = int(input("Digite a sua senha: "))

while usuario != senha and tentativas < 3:
    print("Senha incorreta, por favor tente novamente")
    usuario = int(input("Digite a sua senha: "))
    tentativas += 1

if usuario == senha:
    print("Bem-vindo ao sistema.")
else:
    print("Número máximo de tentativas atingido.")