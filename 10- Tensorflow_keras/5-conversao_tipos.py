import pandas as pd 

#--Carregar a base de dados tratada na etapa anterior--
li = pd.read_csv("limpeza_inconsistencia_outliers.csv")

print("---Antes do Encoding (status_matriculado)---")
print(li["status_matriculado"].head())

#--Transformando texto em números binários(0 e 1)--
li["status_matriculado"] = li["status_matriculado"].map(
    {"sim":1, "não":0}
)

print("\n---Após o Encoding (status_matriculado)---")
print(li["status_matriculado"].head())

#--Salvando o resultado final para o TensorFlow--
li.to_csv("conversao_tipos.csv", index=False)
print("\n-Variáveis codificadas e arquivo final salvo com sucesso!-")