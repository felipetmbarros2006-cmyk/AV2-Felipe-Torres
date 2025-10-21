def calculo_imc(x, y):
    calculo = x / (y ** 2)
    return calculo

def classificar_imc(calculo):
    if calculo < 18.5:
        return "Abaixo do peso", calculo
    elif 18.5 <= calculo <= 25:
        return "Média", calculo
    else:
        return "Acima do peso", calculo
