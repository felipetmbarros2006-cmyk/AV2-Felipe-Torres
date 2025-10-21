while True:
    try:
        numero = float(input("Digite um numero, pode ser qualquer um: "))
        print(numero)
        break
    except ValueError:
        print("Entrada inválida, Por favor tente inserir um numero ")