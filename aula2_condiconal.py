# Sua idade
Idade = 18
# Sua altura
Altura = 1.79
# Nome 
Nome = "Enrico" 
#Voce é estudante
Eh_estudante = False
# Para ver o tipo de variavel 
type(Eh_estudante)

#2 - O usuario digita sua idade
#  - Converta essa entrada para numero 
#  - Some 5 anos e mostre o resultado
Idade = input ("Digite sua idade")
Idade = int(Idade) + 5
print(Idade)

#3 - Soma de Números Inteiros:
# -Leia dois números inteiros e exiba a soma deles
Numero1 = input ("Digite um numero inteiro")
Numero2 = input ("Digite um numero inteiro")
Soma = int(Numero1) + int(Numero2)
print(Soma)

#4 - Média de Três Números Inteiros Enunciado:
#  - Escreva um programa que leia três números inteiros e determine a média deles.
Numero3 = input ("Digite um numero inteiro")
Numero4 = input ("Digite um numero inteiro")
Numero5 = input ("Digite um numero inteiro")
Media = (int(Numero3) + int(Numero4) + int(Numero5))/3
print(Media)

#5 -   Média Ponderada (Padrão Ibmec)
Ap1 = input ("Digite sua nota da Ap1")
Ap2 = input ("Digite sua nota da Ap2")
Ac = input ("Digite sua nota da Ac")
Media_ponderada = (int(Ap1) * 0.4) + (int(Ap2) * 0.4) + (int(Ac) * 0.2)
print(Media_ponderada)

#6 - Manipulação de Strings
#  - Peça o nome completo do usuário
Nome_completo = "Enrico"
Nome_completo.upper()
Nome_completo.split()
len(Nome_completo)