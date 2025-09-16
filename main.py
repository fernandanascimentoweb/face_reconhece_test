import cv2
from deepface import DeepFace
import os


arquivos = os.listdir()

for arquivo in arquivos :
    if "jpg" in arquivo:
        #ler a nossa imagem
        imagem = cv2.imread(arquivo)
        # passar a imagem para o deepface
        resultado = DeepFace.analyze(imagem, actions=("age", "emotion"),) # caso precise forcar o reconhecimento enforce_detection=False

        # ver os resultados da analise
        print(resultado)