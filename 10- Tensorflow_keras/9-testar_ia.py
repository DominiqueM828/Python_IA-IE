import matplotlib.pyplot as plt
import pandas as pd
import tensorflow as tf
from tensorflow import keras

#=========================================================
#1. carregar os dados de teste
#=========================================================

print("--- Carregando os dados de teste ---")
x_test = pd.read_csv("x_teste.csv")
y_test = pd.read_csv("y_teste.csv")

#==========================================================
#2. carregar o cerebro da IA salvo 
#==========================================================

print("--- carregando o modelo ja salvo (.keras) ---")
modelo_preditivo = keras.models.load_model("analisador_notas_v319112026.keras")
print("--- Modelo carregado com sucesso na mémoria do computador")

#=======================================================
#3. Avaliar o modelo (prova final)
#=======================================================

print("\n --- avaliando a IA com os dados que ela nunca viu ---")
resultado_teste = modelo_preditivo.evaluate(x_test, y_test)
print(f"perda (loss) oficial teste: {resultado_teste}")

#=======================================================
# fazer uma previsão com um aluno novo
#=======================================================

print("\n--- Fazendo uma previsão real ---")
#Pegando apenas o primeiro aluno da base de teste para simular um caso real 
aluno_exemplo = x_test.head(1)
nota_final = y_test.head(1)

#A IA faz previsão
previsao =modelo_preditivo.predict(aluno_exemplo)

print(f"Dados dos analizado:\n{aluno_exemplo}")
print(f"Nota real (Gabarito):\n{nota_final}")
print(f"nota prevista pela IA:\n{previsao[0][0]:.2f}")

#=======================================================
# Gerando o gráfico de avaliação
#=======================================================
print("---Gerando o gráfico de dispersão (Previsão vs Prova Real)---")
#Ireamos prever todas as notas da base de teste para comparar no gráfico 
previsoes_todas = modelo_preditivo.predict(x_test)
plt.figure(figsize=(6,6))
plt.scatter(y_test, previsoes_todas,color="blue",alpha=0.7)
plt.title("Notas reais vs Notas previstas IA")
plt.xlabel("Nota Real (Gabarito)")
plt.ylabel("Nota Prevista pela IA")
plt.grid(True)

# Linha de referência perfeita (onde previsão = real)
plt.plot([0,1],[0,1], color="red",linestyle="--")
plt.show()