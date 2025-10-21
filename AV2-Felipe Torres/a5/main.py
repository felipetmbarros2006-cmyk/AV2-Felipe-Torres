from IMC import calculo_imc, classificar_imc

while True:
    try:
        peso = float(input("Digite seu peso em quilos: "))
        altura = float(input("Digite sua altura em metros: "))

        if peso < 0 or altura < 0:
            print("Numeros inválidos tente novamente.")
            continue
        break
    except ValueError:
        print("Entrada inválida tente novamente.")
        continue

try:
    resultado_calculo = calculo_imc(peso, altura)
    print(f"Seu peso é:  {resultado_calculo:.2f}")
    print(f"Classificado como: " ,classificar_imc(resultado_calculo))
except ZeroDivisionError:
    print("Nenhum dos valores pode ser 0!")


