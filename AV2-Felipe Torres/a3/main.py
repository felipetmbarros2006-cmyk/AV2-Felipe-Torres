from funcoes_bolsa import cara_ou_barata

while True:
    try:
        valor_acao = float(input("Digite o valor da ação: "))
        if valor_acao < 0:
            print("Valor inválido, tente novamente!")
            continue
        else:
            break
    except ValueError:
        print("Entrada inválida! Digite um número válido.")
        continue
valor = cara_ou_barata(valor_acao)

if valor == 1:
    print("Ação está cara! Compre com cuidado.")
else:
    print("Ação está barata!")