from desconto import descontar

valor = float(input("Digite o valor do produto: "))

while valor < 0:
    print("Valor inválido, tente novamente")
    valor = float(input("Digite o valor do produto: "))


valor_com_desconto = descontar(valor)
print(f"Preço original: {valor}")
print(f"Preço com desconto: {valor_com_desconto}")
