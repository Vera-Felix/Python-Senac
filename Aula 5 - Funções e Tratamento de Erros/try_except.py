# Tratamento de erro simples - usuário final:

try:
    n1 = int(input("N1: "))
    n2 = int(input("N2: "))
    resultado = n1 + n2
    print(f"Resultado: {resultado}")
    
except ValueError:
    print("Ocorreu um erro! Você deve digitar números inteiros.")
    
# Tratamento de erro com uso do 'ValueError' no except (na exceção)
 
try:
    n1 = int(input("N1: "))
    n2 = int(input("N2: "))
    resultado = n1 + n2
 
    print(f"Resultado: {resultado}")
 
except ValueError as e:
    print(f"O que aconteceu? {e}")