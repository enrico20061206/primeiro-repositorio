# DIcionario 
dicionario = {}
dicionario = {
    1: "cachorro",
    2: "gato",
    3: "passaro"
}
dicionario[3]

# Lista dicionario 
# 1
aluno = {
    "nome": "Enrico",
    "idade": "23",
    "curso": "Biblioteconomia"
}
nome = print(aluno["nome"])
idade = print(aluno["idade"])
curso = print(aluno["curso"])
aluno["idade"] = 100

#2 
produto = {
    "nome": "Teclado Mecânico",
    "preco": 350.00,
    "estoque": 10
}
produto["marca"] = "apple"
produto["preco"] = 320.00
produto["estoque"] -= 2
del produto["marca"]

print(produto)

#3
notas = {
    "Alice": 8.5,
    "Bruno": 7.0,
    "Carla": 9.2,
    "Daniel": 6.8
}
print("Nota dos alunos")
for key, value in notas.items():
    print(f"{key}: {value}")

notas.keys()
notas.values()

media = sum(notas.values()) / len(notas)
print(media)

#4
numeros = {"a": 10, "b": 20, "c": 30}
soma = sum(numeros.values())
print(soma)

#5
lista = ["maçã", "banana", "laranja", "maçã", "banana", "maçã"]
frequencia = {}
for intem in lista:
    if intem in frequencia:
        frequencia[intem] += 1
    else:
        frequencia[intem] = 1
print(frequencia)

#6 
produtos = {"caneta": 10, "mochila": 80, "caderno": 45, "notebook": 3000}
filtro = {}
for produto, preço in produtos.items():
    if preço >= 50:
        filtro[produto] = preço
print(filtro)
#7
tradutor = {
    "door": "porta",
    "cat": "gato",
    "dog": "cachorro"
}
palavra = input("Digite a palavra em ingles").lower()
if palavra in tradutor:
    print(f"Traduçao: {tradutor[palavra]}")
else:
    print("Palavra nao encontrada")

#8 
Lista_de_compras = {}
produto = input("Digite o produto")
Quantidade = int(input("Digite a quantidade"))
if produto in Lista_de_compras:
        Lista_de_compras[produto] = Lista_de_compras[produto] + Quantidade
else:
    Lista_de_compras[produto] = Quantidade  
print(Lista_de_compras) 

#9
turma = {
    "Ana": {"idade": 17, "notas": [8, 9, 7]},
    "Pedro": {"idade": 18, "notas": [6, 7, 8]},
    "Mariana": {"idade": 17, "notas": [9, 10, 8]}
}
T2 = {}

turma["Enrico"] = {"idade": 18, "notas": [5,7,9]}
print(turma)

for K,V in turma.items():
    md = sum(V["notas"])/len(V["notas"])
    print(f"{K}: Media {md}")
    T2[K] = md

mx = max(T2.values())
print(f"a maior media foi {mx}")

#10
funcionarios = {}

for i in range(3):  # vai cadastrar 3 funcionários como exemplo
    nome = input("Nome: ")
    cargo = input("Cargo: ")
    salario = float(input("Salário: "))

    funcionarios[nome] = {"Cargo": cargo, "Salário": salario}


nome_consulta = input("\nDigite o nome do funcionário para consultar: ")
if nome_consulta in funcionarios:
    print(f"Nome: {nome_consulta}")
    print(f"Cargo: {funcionarios[nome_consulta]['Cargo']}")
    print(f"Salário: R$ {funcionarios[nome_consulta]['Salário']:.2f}")
else:
    print("Funcionário não encontrado.")
