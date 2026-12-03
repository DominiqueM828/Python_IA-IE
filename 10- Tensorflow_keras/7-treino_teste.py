import pandas as pd
from sklearn.model_selection import train_test_split

#--Carregar a base tratada e normalizada na etapa anterior
df = pd.read_csv("escala_tensorflow.csv")

#--Separando as colunas do arquivo X e Y--
x = df.drop(columns=["nome","id_aluno","email", "nota_2"])
y = df["nota_2"]
#===========================================================
#print("---Imprimindo as 1ª linhas do 'x'---")
#print(x.head(5))

#print("---Imprimindo as 1ª linhas do 'y'---")
#print(y.head(5))
#============================================================
#--Dividir os dados: 80% para treino e 20% para teste
x_train, x_test, y_train, y_test = train_test_split(
    x,y, test_size=0.2,random_state=42
)
print("\n Dados divididos e prontos para alimentar a Rede Neural do TensorFlow")

#--Gravando os 4 arquivos usados para treino e teste da Rede Neural
x_train.to_csv("x_treino.csv", index=False)
x_test.to_csv("x_teste.csv", index=False)
y_train.to_csv("y_treino.csv", index=False)
y_test.to_csv("y_teste.csv", index=False)

print("\nSucesso! Os arquivos foram gerados e salvos na pasta.")