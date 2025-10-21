from divisao import dividir

while True:
    try:
        numero1 = int(input("Digite um numero: "))
        numero2 = int(input("Digite outro numero: "))
        if numero1 <= 0 or numero2 <= 0:
            print("Valor inválido")
            continue
        break
    except ValueError:
        print("Entrada inválida tente novamente")

calculo = dividir(numero1, numero2)
print(f"O resultado da divisão é: {calculo}")