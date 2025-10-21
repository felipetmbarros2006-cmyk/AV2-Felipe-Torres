while True: 
    try:
        n = int(input("Digite um número inteiro: "))
        resultado = 10 / n
        print("Resultado da divisão:", resultado)
    except ValueError:
        print("Entrada inválida, tente novamente")
    except ZeroDivisionError:
        print("Erro: Divisão por zero não é permitida.")
