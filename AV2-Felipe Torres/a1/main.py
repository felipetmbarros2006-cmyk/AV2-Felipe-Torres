from verificar import funcao_verificar_login

email = str(input("Digite seu e-mail: ")).strip().lower()
senha = str(input("Digite sua senha: ")).strip().lower()

resposta = funcao_verificar_login(email, senha)

print(resposta)

while resposta == False:
    email = str(input("Digite seu e-mail: ")).strip().lower()
    senha = str(input("Digite sua senha: ")).strip().lower()
    
    resposta = funcao_verificar_login(email, senha)
    print(resposta)

