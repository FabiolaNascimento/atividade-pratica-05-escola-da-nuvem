# Programa que calcula desconto em produto

preco = float(input("Digite o preço do produto: R$ "))
desconto = float(input("Digite o percentual de desconto (%): "))

valor_desconto = preco * (desconto / 100)
preco_final = preco - valor_desconto

print(f"Preço original: R$ {preco:.2f}")
print(f"Desconto: {desconto:.1f}%")
print(f"Preço final: R$ {preco_final:.2f}")
