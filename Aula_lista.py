#Exercicio feito em aula
lista = []
nome = "Enrico"
idade = 18
email = "enricomirandazuliani@gmail.com"
lista = [nome, idade, email]
lista[1]

Lista_Temperatura = [10, 11, 12, 13, 19, 32, 33]
for temp in Lista_Temperatura:
    if temp >= 30:
        print("Dia quente")
    else:
        print("Dia aradavel")

senha = int(input("Digite sua senha"))
while senha != 1234:
    print("senha incorreta")
    senha = int(input("Digite sua senha"))
print("senha correta")
s_correta = 1234
while True :
    tentativa = int(input("Digite sua senha"))
    if tentativa == senha:
        print("senha correta")
    else:
        print("senha incorreta")

#1
lista = ["maça", "banana", "laranja", "uva",]
#2
lista[0]
lista[-1]
#3
lista.insert(4, "manga")
#4
lista.remove("banana")
print(lista)
#5
indice = lista.index("laranja")
lista[1] = "abacaxi"

#6
lista_2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#7
soma = sum(lista_2)
print(soma)
#8 
Max = max(lista_2)
Min = min(lista_2)
print(Max)
print(Min)
#9
lista_2.reverse()
print("Lista invertida", lista_2)
#10 
lista_3 = ["Sao paulo", "Rio de Janeiro", "Belo Horioznte", "Curitiba"]
#11
sorted(lista_3)
#12
lista_3.append("Porto Alegre") #adiciona no final da lista
lista_3.insert(4, "Porto Alegre") # adiciona em uma posiçao especifica
print(lista_3)
#13
lista_3.index("Curitiba")
#14
lista_3.remove("Rio de Janeiro")
#15
lista_A = [1, 2, 3]
lista_B = [4, 5, 6]
#16
lista_4 = lista_A + lista_B
#17
print(lista_4)
#18
animais_domesticos = ["Cachorro", "Gato", "Coelho"]
animais_selvagens = ["Leao", "Tigre", "Urso"]
#19
todos_os_animais= animais_domesticos + animais_selvagens
#20
print(todos_os_animais)

# Looping com for

#21
Nomes = ["Ana", "Pedro", "Maria", "Joao"]
#22
for nome in Nomes:
    print(nome)
#23
Nomes_maiusculos = []
for nome in Nomes:
    Nomes_maiusculos.append(nome.upper())
    print(Nomes_maiusculos)
#24 
lista_5 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
for x in lista_5:
    if x % 2 == 0:
        print(x)

for x in range(0,10):
    if x % 2 == 0:
        print(x)

#25
lista_quadrado = []
for y in lista_5:
    lista_quadrado.append(y **2) 
print(lista_quadrado)
#26
Programas = ["pyton", "Java", "C", "Javascript"]
for pr in Programas:
    tamanho = len(pr)
    print(f"{tamanho} letras")

#27 
Idades = [12, 18, 25, 40, 60]
for id in Idades:
    if id >= 18:
        print("De maior")
    else:
        print("De menos")

#28
notas = [5.5, 7.0, 8.3, 4.9, 6.2]
aprovados = 0 
reprovados = 0 
for nt in notas:
    if nt >= 7:
        aprovados += 1
    else:
        reprovados += 1
print(f"{aprovados} aprovados")
print(f"{reprovados} reprovados")
#29
Pa = ["arara", "banana", "radar", "python"]
for P in Pa:
    if P == P[:: -1]:
        print(f"A palavra {P} é um palindromo")
#30
compras = ["arroz", "feijão", "batata", "carne"]
for c in compras:
    print(f"preciso comprar {c}")

#31
num = 1
while num <=10:
    print(num)
    num += 1

#32 

N = int(input("Digite um numero"))
while N != 0:
    print(N)
    N = int(input("Digite um numero"))
print("Programa encerrado")

#33
num = 1
soma = 0
while num <= 100:
    soma += num
    num += 1 
print(soma)

#34
Senha = int(input("Chute um nuemro ate acertar"))
while Senha != 7:
    print("Errou tente novamente")
    Senha = int(input("Chute um nuemro ate acertar"))
print("Acertou parabens")

#35
num = 2
while num <=20:
    print(num)
    num += 2

