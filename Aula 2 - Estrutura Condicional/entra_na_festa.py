print("Olá, seja bem-vindo ao nosso programa Entra na Festa.")
nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

if idade > 18:
    print("Entrada liberada.")

elif idade > 0 and idade <= 18:
    acompanhado = input("Está acompanhado dos pai? S ou N: ").upper()
    if acompanhado == "S":
        print("Entrada liberada sob condições.")
    else:
        print("Entrada proibida, pois é menor e não está acompanhado dos pais.")

else:
    if idade < 0:
        print("Idade é inválida.")
