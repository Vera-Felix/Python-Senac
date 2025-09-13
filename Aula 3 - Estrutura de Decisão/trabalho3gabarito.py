'''Escreva um programa que verifique se o Jorel entra na feira, atendendo as seguintes condições:

Se Jorel for maior de idade, ele entra na feira.
Se Jorel for menor de idade:

Ele entra se estiver acompanhado dos pais
Senão ele é barrado da feira.

'''

print("Jorel, qual a sua idade?")
idade = int(input("Resposta: "))

# Jorel é maior de idade.
if idade >= 18:
    print("Jorel entrou na feira.")
    carteira = 100
    print("Jorel: Quais são as frutas da banca?")
    #usando listas
    frutas = ["Banana", "Maçã", "Uva", "Pêra"]
    precos = [7.99, 3.59, 12.00, 2.99]
    print(f"Vendedor: Eu tenho as frutas {frutas[0]}, {frutas[1]} e {frutas[3]}")
    print("Jorel: Eu vou comprar todas!")
    carteira_atualizada = carteira - precos[0] - precos[1] - precos[3]
    print(f"Jorel agora tem na carteira R$ {carteira_atualizada:.2f}")
    print(" ----  Fim do programa  -----")

# Jorel é menor de idade.
elif idade >= 0 and idade < 18:
    print("Você está acompanhado dos seus pais?")
    resposta = input("Digite S para sim ou N para não: ").upper()
    # Jorel está acompanhado?
    if resposta == "S":
        print("Você pode entrar na feira com seus pais.")
        print("Jorel entrou na feira.")
        # Repetição da parte que o Jorel compra
        carteira = 100
        print("Jorel: Quais são as frutas da banca?")
        #usando
        frutas = ["Banana", "Maçã", "Uva", "Pêra"]
        precos = [7.99, 3.59, 12.00, 2.99]
        print(f"Vendedor: Eu tenho as frutas {frutas[0]}, {frutas[2]} e {frutas[3]}")
        print("Jorel: Eu vou comprar todas!")
        carteira_atualizada = carteira - precos[0] - precos[2] - precos[3]
        print(f"Jorel agora tem na carteira R$ {carteira_atualizada:.2f}")
        print(" ----  Fim do programa  -----")
    else:
        print("Você não confirmou se está acompanhado dos seus pais. Você não entrar na feira.")
# Tratamento de erro
else:
    print("Você não digitou uma idade válida")

