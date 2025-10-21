while True:
    try:
        print("-------Divisão de somente dois numeros, não utilize '0'-------- ")
        n1 = float(input("Digite um numero: "))
        n2 = float(input("Digite outro numero: "))
        if n1 < 0 or n2 < 0:
            print("Valor inválido tente novamente")
            continue
    except ValueError:
        print("Entrada inválida, tente novamente")
        continue
    try:
        resultado = (n1 / n2)
        print(f"O resultado é: {resultado:.2f} ")
        break
    except ZeroDivisionError:
        print("Nenhum dos dois valores pode ser zero")
        break
