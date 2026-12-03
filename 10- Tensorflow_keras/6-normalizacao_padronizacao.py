import pandas as pd
from sklearn.preprocessing import StandardScaler

#--Carregar a base tratada na etapa anterior--
ct = pd.read_csv("conversao_tipos.csv")

print("---Amostra antes da Normalização--")
print(ct.head())

#--Separar quais colunas queremos normalizar--
colunas_normalizar = ["idade", "nota_1", "nota_2"]

#--Inicializar o padronizador--
scaler = StandardScaler()

#--Aplicar a normalização nas colunas escolhidas--
ct[colunas_normalizar] = scaler.fit_transform(
    ct[colunas_normalizar]
)

print("\n---Amostra após a Normalização (Escalonada)---")
print(ct.head())

#--Salvar o arquiivo 100% pronto para o treinamento no TensorFlow/ Keras--
ct.to_csv("escala_tensorflow.csv", index=False)
print("\n O dataset astá pronto para alimentar a rede neural!")