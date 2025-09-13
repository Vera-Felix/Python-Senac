print("Calculadora")
# Função Menu
def menu():
    print("Bem-vindo a Calculadora v1")
    print('''
        1. Soma
        2. Subtração
        3. Sair
 ''')
    global opcao
    opcao = input("> ")
 
#Função Soma
def soma(x, y):
    return x + y
 
#Função Subtração
def subtracao(z, w):
    return z - w
 
#O programa
menu()
if opcao == "1":
    x = float(input("Valor de N1: "))
    y = float(input("Valor de N2: "))
    resultado = soma(x, y)
    print(resultado)
 
elif opcao == "2":
    z = float(input("Valor de N1: "))
    w = float(input("Valor de N2: "))
    resultado = subtracao(z, w)
    print(resultado)
else:
    print("Fim")