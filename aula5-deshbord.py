import streamlit as st 
import pandas as pd 

st.title("Meu primeiro Dashbord")
st.text("Meu nome é Enrico")
st.button("Aperte aqui")
st.slider("Idade",0,100,25)
df = pd.read_csv("imoveis_brasil.csv")
st.dataframe(df)


import matplotlib.pyplot as plit
import pandas as pd 
file = "empresas_desempenho.csv"
df = pd.read_csv(file)
df.head()

# Grafico de barras 
df_grouped = df.groupby("Setor")["Receita"].sum().reset_index()
fig = plit.figure(figsize=[8,5])
plit.bar(df_grouped["Setor"],df_grouped["Receita"])
plit.title("Grafico de barras receita x ano")
plit.xlabel("Setor")
plit.ylabel("Receita")
plit.show() 
st.pyplot(fig)