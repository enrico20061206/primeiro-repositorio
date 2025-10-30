Dia = 8
mes = "Dezembro"
ano = 2006
print("voce nasceu no dia {} do mes de {} de {}".format(Dia,mes,ano))

valor_da_casa=int(input("digite o valo da casa"))
salario=int(input("digite seu salario"))
anos=int(input("digite em quantos anos voce pretende pagar"))
prestaçao = valor_da_casa/(anos*12)
print("o valor da prestaçao é", prestaçao)
if prestaçao > salario*0.3:
    print("emprestimo negado")
else:
    print("emprestimo autorizado")


v1 = int(input())
v2 = int(input())
if v1 > v2:
    print("o maior valor é",v1)
elif v2 > v1:
    print("o maior valor é",v2)
elif v1 == v2:
    print("os valores sao iguais")


s = 0
for c in range(1,500,2):
    if c % 3 == 0:
        s =+ c
print(s)

n = int(input("Digite o numero da tabuada"))
v = int(input("Digite ate onde vai a sua tabuada"))

for x in range (0,(n*v)+1,n):
    print(x)

s = 0
for x in range(0,6):
    z =int(input("Digite um numero"))
    if z %2 == 0:
        s += z
print(s)

p = str(input("DIgite uma palavra"))
if p == p[::-1]:
    print("a palavra",p,"é um palindromo")
else:
    print("nao é um palindromo")

while c != 0:
    c = int(input("Digite um numero"))
    print(c)
print("programa encerrado")


valores = []
for v in range(0,5):
        valores.append(int(input("digite um numero")))
f = max(valores)
l = min(valores)
print(f"os valores digitados foram: {valores}")
print(f"o valor maximo é {f} e se encontra na posiçao {valores.index(f)}")
print(f"o valor minimo é {l} e se encontra na posiçao {valores.index(l)}")

lista = []
continuar = ""
while continuar != "n":
    num = int(input("digite um numero"))
    if num in lista:
        print("numero duplicado tente novamente")
    else:
        lista.append(num)
        print("numero adicionado com sucesso")
    continuar = str(input("voce deseja continuar? s/n"))
print(f"Os numeros da lista sao: {sorted(lista)}")

dados = []
conteudo = []
Continuar = ""
maiorid=menorid=0
while Continuar != "n":
    dados.append(str(input("Digite seu nome")))
    dados.append(int(input("Digite sua idade")))
    conteudo.append(dados[:])
    dados.clear()
    Continuar = str(input("Voce deseja continuar? s/n"))
for i in conteudo:
    if i[1] >= 18:
        maiorid += 1
    else:
        menorid += 1
for c in conteudo:
    print(f"O aluno {c[0]} tem {c[1]} anos de idade")
print(f"No total existem {maiorid} maiores de idade e {menorid} menores de idade")


cadastro = []
tudo = []
encerrar = ""
while encerrar != "s":
    cadastro.append(str(input("digite seu nome")))
    cadastro.append(int(input("digite seu peso")))
    tudo.append(cadastro[:])
    cadastro.clear()
    encerrar = str(input("voce deseja encerrar o programa? s/n"))
print(f"{len(tudo)} pessoas foram cadastradas")
print(tudo)
for t in tudo:
    print(f"{t[0]} pesa {t[1]}")


pessoas = {
    "nome":"enrico",
    "idade": 18,
    "genero": "M"
}
print(pessoas)


estado = {}
Brasil = []
enc = ""
while enc != "n":
    estado["uf"] = str(input("Digite a unidade federativa"))
    estado["sigla"] = str(input("Digite a sigla do estado"))
    Brasil.append(estado.copy())
    estado.clear()
    enc = str(input("Voce deseja continuar? s/n"))
for v in Brasil:
    print(f"{v["uf"]} tem a sigla {v["sigla"]} ")






turma = {
    "Ana": {"idade": 17, "notas": [8, 9, 7]},
    "Pedro": {"idade": 18, "notas": [6, 7, 8]},
    "Mariana": {"idade": 17, "notas": [9, 10, 8]}
}

turma["Enrico"] = {"idade": 18,"notas":[9,9,10]}
for k,v in turma:
    m = v 
print(turma)
