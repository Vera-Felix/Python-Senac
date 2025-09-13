# Criar a função SEM PARÂMETROS
def soma():
    n1 = int(input("N1: "))
    n2 = int(input("N2: "))
    resultado = n1 + n2
    print(f"Resultado: {resultado}")
 
# Chamar a função
# soma()
 
# Criar função COM PARÂMETROS
def subtracao(n1, n2):
    resultado = n1 - n2
    return resultado
 
# PROGRAMA
numero1 = int(input("N1: "))
numero2 = int(input("N2: "))
 
conta = subtracao(numero1, numero2)
 
print(f"Resultado é: {conta}")