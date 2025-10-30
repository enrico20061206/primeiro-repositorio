# 1. Par ou impar
# Leia um numero inteiro e informe se é impar ou par
num1 = input ("Digite um numero")
if int(num1) % 2 == 0:
   print("O numero é Par")
else:
   print("O numero é impar")

# 2. Aprovado ou Reprovado
# - Leia a nota final de um aluno e diga se ele está:
# - Aprovado, se a nota for maior ou igual a 7.
# - Reprovado, se a nota for menor que 7.
Ap1 = input ("Digite sua nota da Ap1")
Ap2 = input ("Digite sua nota da Ap2")
Ac = input ("Digite sua nota da Ac")
Media_ponderada = (float(Ap1) * 0.4) + (float(Ap2) * 0.4) + (float(Ac) * 0.2)
if float(Media_ponderada) >= 7:
   print("Aprovado")
else:
   print("Reprovado")

#3. Cálculo de Desconto
#Leia o valor de uma compra.
#- Se o valor for maior que 100, aplicar 10% de desconto.
#- Caso contrário, não aplicar desconto.
#- Mostrar o valor final.
Preço = float(input ("DIgite o preço do produto"))
if Preço > 100:
   Preço_final = Preço * 0.9
   print(f'O preço com desconto é: {Preço_final}')
else: 
   Preço_final = Preço
   print(f"O preço é {Preço_final}")

# 4. Conversão de Temperatura
# Leia a temperatura em Celsius e converta para Fahrenheit usando a fórmula:
# F = (C x 9/5) + 32.
T1 = float(input ("DIgite a temperatura em Celcius"))
T2 = (T1 * 1.8) + 32
print(f"A temperatura em Fahrenheit é: {T2}")


# 5. Maior Número (Dois Valores)
a = float(input("DIgite o primeiro numero"))
b = float(input("DIgite o segundo numero"))
if a > b:
   print(f"O maior número é: {a}")
elif b > a:
   print(f"O maior número é: {b}")
else:
    print("Os números são iguais")

#6. Maior Número (Três Valores)
#Escreva um programa que leia três números inteiros e determine qual deles é o maior.
#Entrada: Três números inteiros.
#Saída: O maior número.
N1 = int(input("Digite um numero"))
N2 = int(input("Digite um numero"))
N3 = int(input("Digite um numero"))
if N1 > N2 and N1 > N3:
   print(N1)
if N2 > N1 and N2 > N3:
   print(N2)
if N3 > N2 and N3 > N2:
   print(N3)
if N1 == N2 == N3:
   print ("Os numeros são iguais")   

# 7. Calculadora Simples
# Crie uma calculadora simples que permita ao usuário realizar operações básicas: soma (+), subtração (-), multiplicação (*) e divisão (/).
A = float(input("Digite um numero"))
Operaçao = input("Digite o simbolo da operão")
B = float(input("Digite um numero"))
if Operaçao == "+":
  resultado =  A + B
elif Operaçao == "-":
  resultado = A - B 
elif Operaçao == "*":
  resultado = A * B
elif Operaçao == "/":
    if B != 0:
      resultado = A / B
    else:
        resultado = "Operação inválida (divisão por zero)"
else:
   resultado = "Operaçao invalida (simbolo nao reconhecido)"
print (resultado)

#8 Contagem de Números
#Leia uma sequência de números inteiros e conte quantos são positivos, negativos e zeros.
#Entrada: Lista de números inteiros (o usuário decide quantos números serão inseridos).
#Saída: Quantidade de números positivos, negativos e zeros.
positivo = 0
negativo = 0 
zeros = 0 
quantidade = int(input("Quantos numeros voce vai digitar"))
for i in range(quantidade):
   Numero = float(input("Digite a sequencia de numeros"))
   if Numero > 0:
      positivo += 1
   elif Numero < 0:
      negativo += 1
   else:
      zeros += 1
print(f"numeros positivos: {positivo}")
print(f"Numeros negativos: {negativo}")
print(f"Zeros: {zeros}")

#9. Ano Bissexto
#Leia um número inteiro representando um ano e verifique se ele é bissexto ou não.
#Entrada: Um ano (número inteiro).
#Saída: "Bissexto" ou "Não é bissexto"
ano = int(input("Digite o ano"))
if ano % 4 == 0:
   print("O ano é bissexto") 
else:
   print("O ano nao é bissexto")

#10. Intervalo de Idade
#Leia a idade de uma pessoa e informe se ela está na faixa etária permitida (18 a 65 anos).
#- Se a idade estiver entre 18 e 65 (inclusive), mostrar: "Dentro da faixa permitida".
#- Caso contrário, mostrar: "Fora da faixa permitida".
idade = int(input("Digite sua idade"))
if idade >= 18 and idade <= 65:
   print("Idade dentro da faixa")
else: 
   print("Idade fora da faixa")

#11. Acesso ao Sistema
#Leia o usuário e a senha digitados.
# Se usuário == "admin" e senha == "1234", mostrar: "Acesso permitido".
#- Caso contrário, mostrar: "Acesso negado".
Usuario = input("Digite seu usuario")
Senha = input("Digite sua senha") 
if Usuario == "admin" and Senha == "1234":
   print("Acesso permitido")
else:
   print("Acesso negado")

#12 Voto Obrigatório
#Leia a idade de uma pessoa.
#- Se a idade for menor que 16, mostrar "Não vota".
#- Se a idade for entre 18 e 70, mostrar "Voto obrigatório".
#- Caso contrário, mostrar "Voto facultativo".
idade = int(input("Digite sua idade"))
if idade < 16:
   print("Nao vota")
elif idade >= 16 and idade < 18 or idade >= 70:
   print("Voto facultativo")
elif idade >= 18 and idade < 70:
   print("Voto obrigatatorio")

#13 Número Fora de Intervalo							
#Leia um número inteiro e verifique:
Digito = int(input("DIgite um numero"))
if Digito >= 10 and Digito <= 50:
   print("Esta no intervalo")
else:
   print("Nao esta no intervalo")

#14. Aluno Aprovado com Recuperação
#Leia a média final de um aluno.
#- Se a média for >= 7, mostrar "Aprovado".
#- Se a média for >= 5 e < 7, mostrar "Recuperação".
#- Caso contrário, mostrar "Reprovado".
Media_final = float(input("Digite sua nota "))
if Media_final >= 7:
   print("Aprovado")
elif Media_final < 7 and Media_final >=5:
   print("Recuperaçao")
else:
   print("Reprovado")

