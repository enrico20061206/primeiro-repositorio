#Exercício 1 – Faturamento diário
#Você tem um registro de vendas de uma loja durante a semana:
#faturamento = [
 #{"dia": "segunda", "valor": 1200},
 #{"dia": "terça", "valor": 1500},
 #{"dia": "quarta", "valor": 900},
 #{"dia": "quinta", "valor": 1800},
 #{"dia": "sexta", "valor": 2400},
#]
#1. Calcule o faturamento total da semana.
#2. Descubra qual foi o dia de maior faturamento.
#3. Calcule a média de vendas.

faturamento = [
 {"dia": "segunda", "valor": 1200},
 {"dia": "terça", "valor": 1500},
 {"dia": "quarta", "valor": 900},
 {"dia": "quinta", "valor": 1800},
 {"dia": "sexta", "valor": 2400},
]

sum(faturamento.value())
print