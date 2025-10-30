# Exercício 1 – Faturamento diário
faturamento = [
    {"dia": "segunda", "valor": 1200},
    {"dia": "terça", "valor": 1500},
    {"dia": "quarta", "valor": 900},
    {"dia": "quinta", "valor": 1800},
    {"dia": "sexta", "valor": 2400},
]

# 1. Faturamento total
total = sum(f["valor"] for f in faturamento)

# 2. Dia de maior faturamento
maior = max(faturamento, key=lambda x: x["valor"])

# 3. Média de vendas
media = total / len(faturamento)

print("Exercício 1:")
print("Faturamento total:", total)
print("Dia de maior faturamento:", maior["dia"])
print("Média de vendas:", media)
print("-" * 50)


# Exercício 2 – Estoque de produtos
estoque = {
    "notebook": [5, 7, 3],
    "mouse": [20, 25, 18],
    "teclado": [12, 14, 9],
}

totais = {produto: sum(qtd) for produto, qtd in estoque.items()}
menor = min(totais, key=totais.get)

print("Exercício 2:")
print("Totais:", totais)
print("Produto com menor estoque:", menor)
print("-" * 50)


# Exercício 3 – Funcionários e salários
funcionarios = [
    {"nome": "Ana", "salario": 4500, "departamento": "RH"},
    {"nome": "Carlos", "salario": 7000, "departamento": "TI"},
    {"nome": "Beatriz", "salario": 5200, "departamento": "Financeiro"},
    {"nome": "João", "salario": 4800, "departamento": "TI"},
]

folha = sum(f["salario"] for f in funcionarios)
mais_rico = max(funcionarios, key=lambda x: x["salario"])

salarios_departamento = {}
for f in funcionarios:
    depto = f["departamento"]
    salarios_departamento.setdefault(depto, []).append(f["salario"])

print("Exercício 3:")
print("Folha total:", folha)
print("Maior salário:", mais_rico["nome"])
print("Salários por departamento:", salarios_departamento)
print("-" * 50)


# Exercício 4 – Pesquisa de satisfação
avaliacoes = {
    "loja A": [8, 9, 7, 10, 6],
    "loja B": [5, 7, 6, 8, 7],
    "loja C": [9, 8, 9, 10, 9],
}

medias = {loja: sum(notas)/len(notas) for loja, notas in avaliacoes.items()}
melhor = max(medias, key=medias.get)

print("Exercício 4:")
print("Médias:", medias)
print("Loja com maior média:", melhor)
print("-" * 50)


# Exercício 5 – Controle de vendas
vendas = [
    {"vendedor": "Marcos", "itens": {"notebook": 2, "mouse": 5}},
    {"vendedor": "Lucia", "itens": {"notebook": 1, "teclado": 3}},
    {"vendedor": "Paula", "itens": {"mouse": 4, "teclado": 2}},
]

total_notebooks = sum(v["itens"].get("notebook", 0) for v in vendas)
vendedor_top = max(vendas, key=lambda v: sum(v["itens"].values()))["vendedor"]

consolidado = {}
for v in vendas:
    for item, qtd in v["itens"].items():
        consolidado[item] = consolidado.get(item, 0) + qtd

print("Exercício 5:")
print("Notebooks vendidos:", total_notebooks)
print("Maior vendedor:", vendedor_top)
print("Consolidado:", consolidado)
print("-" * 50)


# Exercício 6 – Classificação de produtos por preço
produtos = [
    {"nome": "Notebook", "preco": 3500},
    {"nome": "Mouse", "preco": 80},
    {"nome": "Teclado", "preco": 150},
    {"nome": "Cadeira", "preco": 900},
]

classificacao = {}
for p in produtos:
    if p["preco"] <= 100:
        tipo = "barato"
    elif p["preco"] <= 1000:
        tipo = "médio"
    else:
        tipo = "caro"
    classificacao[p["nome"]] = tipo

print("Exercício 6:")
print("Classificação:", classificacao)
print("-" * 50)


# Exercício 7 – Avaliação de desempenho de funcionários
funcionarios = [
    {"nome": "Ana", "nota": 9},
    {"nome": "Carlos", "nota": 6},
    {"nome": "Beatriz", "nota": 4},
    {"nome": "João", "nota": 7},
]

avaliacao = {}
for f in funcionarios:
    if f["nota"] >= 8:
        situacao = "Excelente"
    elif f["nota"] >= 5:
        situacao = "Regular"
    else:
        situacao = "Precisa melhorar"
    avaliacao[f["nome"]] = situacao

print("Exercício 7:")
print("Avaliação:", avaliacao)
print("-" * 50)


# Exercício 8 – Controle de estoque com alerta
estoque = {
    "notebook": 3,
    "mouse": 25,
    "teclado": 8,
    "monitor": 2
}

print("Exercício 8:")
for produto, qtd in estoque.items():
    if qtd < 5:
        status = "Estoque crítico"
    elif qtd < 10:
        status = "Estoque baixo"
    else:
        status = "Estoque adequado"
    print(produto, "-", status)
print("-" * 50)


# Exercício 9 – Análise de vendas por região
vendas = [
    {"regiao": "Sul", "valor": 12000},
    {"regiao": "Norte", "valor": 8000},
    {"regiao": "Sudeste", "valor": 20000},
    {"regiao": "Centro-Oeste", "valor": 5000},
]

situacao_regioes = []
for v in vendas:
    if v["valor"] >= 10000:
        situacao = "Meta atingida"
    else:
        situacao = "Meta não atingida"
    situacao_regioes.append({"regiao": v["regiao"], "situacao": situacao})

print("Exercício 9:")
print(situacao_regioes)
print("-" * 50)


# Exercício 10 – Cálculo de desconto em compras
compras = [
    {"cliente": "Maria", "valor": 450},
    {"cliente": "José", "valor": 1200},
    {"cliente": "Clara", "valor": 3000},
]

resultado = []
for c in compras:
    if c["valor"] < 500:
        desconto = 0.05
    elif c["valor"] < 2000:
        desconto = 0.10
    else:
        desconto = 0.15
    valor_final = c["valor"] * (1 - desconto)
    resultado.append({
        "Cliente": c["cliente"],
        "Valor Original": c["valor"],
        "Desconto (%)": desconto*100,
        "Valor Final": round(valor_final, 2)
    })

print("Exercício 10:")
print(resultado)
print("-" * 50)