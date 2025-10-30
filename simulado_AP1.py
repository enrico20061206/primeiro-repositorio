#1
lista_de_compras = [15,20,25,30]
sum(lista_de_compras)
#2
estoque = {"notebook": 5, "mouse": 12, "teclado": 8}
estoque["monitor"] = 5
print(estoque)
3# 
nota = float(input("DIgite a sua nota"))
if nota >= 7:
    print("Aprovado")
elif nota >= 5 and nota <= 6.9:
    print("Recuperaçao")
else:
    print("reprovado")
#4
cidades = ["São Paulo", "Nova York", "Rio de Janeiro", "Chicago", "Brasília", "Los Angeles"]
cidades_brasileiras = ["São Paulo", "Rio de Janeiro", "Brasília"]
for c in cidades:
    if c in cidades_brasileiras:
        print(f"A cidade {c} é brasileira")
#5
avaliacoes = {
  "Norte": [7, 8, 6, 5, 9],
  "Sul": [8, 9, 7, 10, 6],
  "Sudeste": [9, 8, 9, 10, 9]
}
for k,v in avaliacoes.items():
    media = sum(v)/len(v)
    print(f"{k} ficou com a media {media}")