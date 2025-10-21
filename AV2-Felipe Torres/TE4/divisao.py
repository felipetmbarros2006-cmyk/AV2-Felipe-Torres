def dividir(x, y):
    try:
        resultado = x / y
        return resultado
    except ZeroDivisionError:
        return "Não é possivel dividir por 0!"