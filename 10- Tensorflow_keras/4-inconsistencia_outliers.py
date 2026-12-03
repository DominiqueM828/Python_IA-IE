import pandas as pd 

#--Carregando o arquivo anterior-- 
ld = pd.read_csv("limpeza_duplicadas.csv")

#--Tratamento de Incosistências de Texto--
#-Mostrar os valores únicos Antes da limpeza-
print("Antes da limpeza de texto")
print(ld["status_matriculado"].unique())

#--Padronizar: .str.strip() -> Remove espaços extras nas pontas e str.lower() -> Padroniza tudo para minúscula 
ld["status_matriculado"] = (
    ld["status_matriculado"].str.strip().str.lower()
)

#--Mostra os valores únicos depois da limpeza--
print("\n Após a limpeza de texto")
print(ld["status_matriculado"].unique())

#--Tratamentos de OUTLIERS--
#-Filtra e mantém apenas alunos com idades válidas-
ld = ld[(ld["idade"] >= 16) & (ld["idade"] <= 50)]

#--Corrige de forma cirúrgica notas inválidas--
ld.loc[ld["nota_1"] > 10, "nota_1"] = 10
ld.loc[ld["nota_1"] < 0, "nota_1"] = 0

ld.loc[ld["nota_2"] > 10, "nota_2"] = 10
ld.loc[ld["nota_2"] < 0, "nota_2"] = 0

#--
print("\n Textos padronizados e Otliers tratados com sucesso!")

#--Exibindo os resultados após a limpeza--
#--Mostra o novo painel estátistico (Sem idades fora do limite)
print("\n---Estatística aualizada após tratar os Otliers---")
print(ld.describe())

#--Mostrar a quantidade na tabela após os cortes de idade--
print(f"\nTotal de linhas válidas após os filtros {len(ld)}")

#--Gravando a nova versão no disco--
ld.to_csv("limpeza_inconsistencia_outliers.csv", index=False)
print("\nArquivo salvo com sucesso: 'limpeza_inconsistencia_outliers.csv' criado no diretório!")