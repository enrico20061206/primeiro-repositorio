import pandas
import openpyxl

file = "cadastro_alunos.xlsx"
df = pandas.read_excel(file)
df.head(5)
df.tail(5)
df.sample(5)
df.shape
df.columns
df.dtypes
df.describe()
df.info()

file2 = "imoveis_brasil.csv"
Df = pandas.read_csv(file2)
Df["Tipo_Imovel"].unique()
filtro = Df["Valor_Imovel"] > 1000000
Df.loc[filtro]
# 9
colunas_selecionadas = ["Cidade","Bairro","Valor_Imovel"]
Df2 = Df[colunas_selecionadas]
print(Df2)
# 10
Df_curitiba = Df["Cidade"] == "Curitiba"
Df.loc[Df_curitiba]
# 11
Df.isnull().sum()
#12
Df.sort_values("Valor_Imovel", ascending=True)
# 13
Df["Valor_Imovel"].mean()
# 14
Df["Valor_Imovel"].median()
# 15
Df["Valor_Imovel"].std()
# 16
Df["Valor_Imovel"].min()
Df["Valor_Imovel"].max()
# 17
media = Df["Valor_Imovel"].mean()
F = Df["Valor_Imovel"]>media
df.loc[F]
# 18
area = sum(Df["Valor_Imovel"])/sum(Df["Area_m2"])
print(area)
# 19
dic = {"Cidade" : "Teste", "Valor_Imovel" : 999, "Area_m2" : 100}
Df.loc[len(Df)] = dic
# 20
Df.isnull().sum() 

