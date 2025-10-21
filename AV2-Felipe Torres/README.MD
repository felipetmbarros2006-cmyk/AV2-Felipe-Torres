----------------------------------------AV2 Wagner-----------------------------------

esse é um arquivo README teste só pra criar o costume de fazer
A1 até A6 são as atividades que supostamente não eram necessárias terem Try-Except
porém, eu coloquei na maioria pra criar o costume pra fazer na prova e o professor
não querer quebrar meu código kkkkkk
já as que vão de TE1 até TE4 são as atividades que requeriam o Try-Except
enfim lista das atividades:

A1 = Recebe email e senha como parâmetros e retorna True se ambos forem iguais a 'admin'. Caso contrário, retorna False.

A2 = Recebe o preço de um produto e aplica um desconto de 10%, retornando o valor com desconto aplicado.

A3 = Em funcoes_bolsa.py: há uma função que verifica se o valor de uma ação é caro (acima de 150.99) ou barato (igual ou abaixo desse valor).
Em main.py: o usuário informa o valor da ação, e o programa usa a função anterior para dizer se deve comprar com cuidado ou se a ação está barata.

A4 = Recebe a idade de uma pessoa e retorna:

"Maior de idade" se for 18 anos ou mais.

"Menor de idade" caso contrário.
A5 = A primeira função recebe peso e altura, calcula o IMC com a fórmula peso / (altura ** 2) e retorna o valor.

A segunda função classifica o IMC:

Menor que 18.5 → “Abaixo do peso”

Entre 18.5 e 24.9 → “Peso normal”

25 ou mais → “Acima do peso”

A6 = Recebe o preço de um produto e adiciona 15% de imposto, retornando o valor final com imposto incluído.

TE1 = Este código solicita ao usuário dois números e realiza a divisão entre eles. Ele utiliza estruturas try-except para lidar com dois tipos de erro:

ValueError: caso o usuário insira algo que não seja um número (ex: texto).

ZeroDivisionError: caso o segundo número seja zero, o que causaria erro de divisão.

TE2 = Este código solicita ao usuário dois números e realiza a divisão entre eles. Ele utiliza estruturas try...except para lidar com dois tipos de erro:

ValueError: ocorre quando o usuário insere algo que não é um número (por exemplo, texto).

ZeroDivisionError: ocorre quando o segundo número (o divisor) é zero, o que geraria um erro de divisão por zero.

TE3 = Este código solicita ao usuário que digite um número inteiro e realiza a divisão de 10 por esse número. Ele trata separadamente dois tipos de erro usando try...except:

ValueError: ocorre quando o usuário insere algo que não é um número inteiro.

ZeroDivisionError: ocorre quando o número digitado é zero, o que causaria uma divisão por zero.

TE4 = Este código define uma função dividir(a, b) em um módulo separado (divisao.py) que retorna o resultado da divisão entre dois números. A função trata internamente o erro de divisão por zero com try...except e retorna uma mensagem de erro apropriada se isso ocorrer.

O arquivo main.py realiza a entrada dos dados do usuário, valida os números e utiliza a função dividir para apresentar o resultado.