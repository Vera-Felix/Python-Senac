# 1o. desafio: Crie um programa que converta uma temperatura de Celsius para Fahrenheit e Kelvin.
# O programa deve receber a temperatura em Celsius como entrada e exibir as conversões.

print("Bem-vindo ao Conversor de Temperaturas!")
print("Este programa converte uma temperatura de Celsius para Fahrenheit e Kelvin.")

# temperatura em Celsius
temperatura_celsius = float(input("Digite a temperatura em Celsius: "))

# Converte Celsius para Fahrenheit
temperatura_fahrenheit = (temperatura_celsius * 1.8) + 32

# Converte Celsius para Kelvin
temperatura_kelvin = temperatura_celsius + 273

# Mostra os resultados com os símbolos de temperatura
print(f"A temperatura em Celsius é: {temperatura_celsius:.2f}°C")
print(f"A temperatura em Fahrenheit é: {temperatura_fahrenheit:.2f}°F")
print(f"A temperatura em Kelvin é: {temperatura_kelvin:.2f}K")
