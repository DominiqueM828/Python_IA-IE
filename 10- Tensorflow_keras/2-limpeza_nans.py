import pandas as pd 

#--Carregando o arquivo bruto--
df = pd.read_csv("dados_brutos.csv")

#--Verifica quantos valores nulos temos Antes do Tratamento--
print("---Valores nulos anteriores---")
print(df.isnull().sum())

#--Preencher valores ausentes nas notas com a mediana das respectivas colunas--
mediana_idade = df["idade"].median()
df["idade"] = df["idade"].fillna(mediana_idade  )

mediana_nota1 = df["nota_1"].median()
df["nota_1"] = df["nota_1"].fillna(mediana_nota1)

mediana_nota2 = df["nota_2"].median()
df["nota_2"] = df["nota_2"].fillna(mediana_nota2)

#--Verifica se ainda restam nulos após o tratamento
print("---Valores nulos posteriores---")
print(df.isnull().sum()) 

#--Gravando o arquivo novo sem campos NaNs--
df.to_csv("dados_sem_nan.csv", index=False)