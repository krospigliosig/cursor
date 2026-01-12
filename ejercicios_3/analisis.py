# Función que analiza la media, mediana y desviación estándar del archivo datos.csv
# 1. Leer el archivo datos.csv
# 2. Calcular la media, mediana y desviación estándar
# 3. Generar un gráfico de dispersión con matplotlib

import pandas as pd
import matplotlib.pyplot as plt

def analisis():
    df = pd.read_csv('datos.csv')
    media = df['valor'].mean()
    mediana = df['valor'].median()
    desviacion = df['valor'].std()
    print(f"Media: {media}")
    print(f"Mediana: {mediana}")
    print(f"Desviación estándar: {desviacion}")
    plt.scatter(df['valor'], df['valor'])
    plt.show()
    
analisis()