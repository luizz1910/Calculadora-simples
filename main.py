# Calculadora de Área e Perímetro de Retângulo

# Pede as medidas do retângulo
base = float(input("Digite a base: "))
altura = float(input("Digite a altura: "))

# Calcula área e perímetro
area = base * altura
perimetro = 2 * (base + altura)

# Mostra o resultado, com 2 casas decimais
print(f"Área: {area:.2f}")
print(f"Perímetro: {perimetro:.2f}")