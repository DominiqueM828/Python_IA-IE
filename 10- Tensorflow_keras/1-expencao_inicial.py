#importando a blibioteca pandas com apelido "pd"
import pandas as pd 

# 1 carregar o arquivo csv sujo
db = pd.read_csv("dados_brutos.csv")

# 2 inspecionar as primeiras linhas 
print("---Amostra inicial (Head)---")
print(db.head())

# 3 inspecinar tipos de dados e qtd's valores nulo 
print("---informações estruturais(Info)---")
print(db.info())

#4 estatísticas descritivas para ver médias e possiveis anomalias 
print("---Estatísticas Básicas (Describe)---")
print(db.describe())