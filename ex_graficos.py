import matplotlib.pyplot as plit
import pandas as pd 
file = "empresas_desempenho.csv"
df = pd.read_csv(file)
df.head()
# Grafico de linha
filtro = df["Setor"] == "Comércio"
df_com = df.loc[filtro]
plit.figure(figsize=[8,5])
plit.plot(df_com["Ano"],df_com["Receita"])
plit.title("Grafico de linha receira x ano")
plit.xlabel("Ano")
plit.ylabel("Receita")
plit.show()
# Grafico de barras 
df_grouped = df.groupby("Setor")["Receita"].sum().reset_index()
plit.figure(figsize=[8,5])
plit.bar(df_grouped["Setor"],df_grouped["Receita"])
plit.title("Grafico de barras receita x ano")
plit.xlabel("Setor")
plit.ylabel("Receita")
plit.show()   
# Grafico pizza 
df_Part = df.groupby("Setor")["ParticipacaoMercado"].mean().reset_index()
plit.figure(figsize=[8,5])
plit.pie(df_Part["ParticipacaoMercado"],autopct="%"1.2)
plit.title("Grafico pizza participaçao do mercado x receita")
plit.show() 

print("c")