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


#PERGUNTAS
# 1 -  Distribuição das respostas das avaliações:
print(" 1 - Qual é a distribuição das avaliações?")
print(df["class"].value_counts())

# 2 - Comparação do nível de segurança dos carros com a avaliação do cliente:
print(" 2 - Qual é a relação entre o nível de segurança e a avaliação?")
print(df[df["safety"] == "high"]["class"].value_counts(normalize=True))

# 3 - Análise custo de manutenção x avaliação do cliente:
print(" 3 - Avaliações  custo de manutenção:")
print(df.groupby("maint")["class"].value_counts(normalize=True))

# 4 - Inferência da quantidade de passageiros
print(" 4 - Quantidade de passageiros x avaliação: ")
print(df.groupby("persons")["class"].value_counts(normalize=True))

# 5 - Relação entre tamanho do bagageiro e avaliação
print(" 5 - Avaliação considerando o tamanho do bagageiro:")
print(df.groupby("lug_boot")["class"].value_counts(normalize=True))









