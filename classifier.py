import pickle
import numpy as np

with open("modelo_evasao.pkl", "rb") as arquivo:
    modelo = pickle.load(arquivo)

def prever_situacao(nota_admissao, media_1, media_2, aprovadas_1, aprovadas_2):
    dados = np.array([[aprovadas_2, media_2, aprovadas_1, media_1, nota_admissao]])
    resultado = modelo.predict(dados)[0]
    return resultado