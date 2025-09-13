e# inicío da função
def cadastro(nome, idade, cidade):
    return f"Nome: {nome}\nIdade: {idade}\nCidade: {cidade}"
   
# final da função
 
def divisao(n1, n2):
    result = n1 / n2
    return float(result)
 
# início do programa
while True:
    nomecompleto = input("Qual o seu nome? ")
    anos = int(input("Qual a sua Idade: "))
    local = input("Qual a sua cidade: ")
    print(cadastro(nomecompleto, anos, local))
    try:
        print("Cálculo da divisão")
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
        print(divisao(numero1, numero2))
    except ZeroDivisionError:
        print("Você não pode dividir por zero.")
    except ValueError as e:
        print(f"Houve um erro: {e}")
    except:
        print("Deu ruim! Não sei aonde!")