# inicío da função
def cadastro(nome, idade, cidade):
    return f"Nome: {nome}\nIdade: {idade}\nCidade: {cidade}"
   
# final da função
 
def media(n1, n2, n3):
    return (n1 + n2 + n3) / 3
 
# início do programa
while True:
    nomecompleto = input("Qual o seu nome? ").capitalize()
    anos = int(input("Qual a sua idade: "))
    local = input("Qual a sua cidade: ").capitalize()
    print(cadastro(nomecompleto, anos, local))

    print("Cálculo da média")
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: "))
    numero3 = float(input("Digite o terceiro número: "))
    print(f"A média dos números é: {media(numero1, numero2, numero3)}")
    break