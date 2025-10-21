from idade import maioridade

while True:
    try:
        idade = int(input("Digite sua idade: "))
        if idade <= 0:
            print("Valor inválido tente novamente")
            continue
        else:
            break
    except ValueError:
        print("Entrada inválida, tente novamente")
        continue


Maioridade = maioridade(idade)

if Maioridade == 10:
    print("Menor de idade")
else:
    print("Maior de idade")