from imposto import calculo_imposto

while True:
    try:
        preco = float(input("Digite o preço do produto: "))
        if preco < 0:
            print("Valor inválido, tente novamente")
            continue
        else:
            break
    except ValueError:
        print("Entrada inválida, tente novamente")
        continue

preco_total = calculo_imposto(preco)
print(f"O valor total do produto com imposto é: {preco_total:.2f}")
