import pandas as pd
import tensorflow as tf
from tensorflow import keras

#--Carregamento dos dados de treinamento de Inteligência TensorFlow--
#-Carregando os dados limpos e separados nas etapas anteriores-
print("---1. Carregando os dados ----")
x_train = pd.read_csv("x_treino.csv")
x_test = pd.read_csv("x_teste.csv")
y_train = pd.read_csv("y_treino.csv")
y_test = pd.read_csv("y_teste.csv")

#--Desenhando a estrutura do nosso modelo de inteligência TensorFlow--
#-Modelo Sequential e os Neurônios (O desenho da Planta Baixa)
modelo = keras.Sequential(
    [
    #==1ª Camada: 10 neurônios que recebem as colunas de entrada (x_train)==
    keras.layers.Dense(10, activation="relu", input_shape=[x_train.shape[1]]),
    #==Camada de Saída: 1 neurônio para prever a nota_2
    keras.layers.Dense(1)
    ]
)
#--As regras de Erro e Otimização (O .compile)--
modelo.compile(
    optimizer="adam",
    loss="mse"
)

#--Treinamento da Inteligência Artificíal (A Aula Prática)--
print("---Iniciando o Treinamento da IA---")

#==O método .fit é onde a mágica acontece: entregamos as pistas e o gabarito==
historico = modelo.fit(
    x_train,
    y_train,
    epochs=500, #-Quantas voltas (épocas) a IA vai ler e reestudar toda a base de dados-
    verbose=1 #-Exibe a barra de progresso no terminal a cada ciclo-
)

print("\n===Treinamento concluído com sucesso! A IA aprendeu os padrões.===")

#--Salvando o modelo treinado--
print("\n Salvando o cérebro da IA em arquivo")
modelo.save("analisador_notas_v319112026.keras")
print("Modelo salvo com sucesso como 'analisador_notas_v319112026.keras'!")