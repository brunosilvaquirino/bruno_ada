import pandas as pd

df = pd.read_csv("car.data", header=None)
df.columns = ["buying", "maint", "doors", "persons", "lug_boot", "safety", "class"]
df.head()

print(df.head(10))

#Verificar as informações gerais do dataset:
df.info()
df.describe(include="all")


#Verificar se há valores nulos:
df.isnull().sum()
print(df.isnull())

#Verificar se há valores únicos:
df.nunique()
print(df.nunique())

#Consultar as variáveis da base de dados:
print(df.dtypes)








