import pandas as pd

#--Carrega o arquivo sem NaNs--
dn = pd.read_csv("dados_sem_nan.csv")

#--Verifica os números de linhas antes de remover as duplicadas--
print(f"Total de linhas Antes da limpeza de duplicadas {len(dn)}")

#--Filtrar e exibir apenas as linhas duplicadas--
linhas_dupli = dn[dn.duplicated(keep=False)]
print("Linhas Duplicadas")
print(linhas_dupli)

#--Remover linhas que são cópias fiés umas das outras--
dn.drop_duplicates(inplace=True)

#--Verificar o número de linhas após a remoção--
print(f"Total de linhas Após a limpeza de duplicadas {len(dn)}")

#--Salvar o resultado de linhas Após a remoção--
dn.to_csv("limpeza_duplicadas.csv", index=False)