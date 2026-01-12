# Programa para contar palabras en archivos de texto
# 1. Pedir al usuario la ruta de un archivo de texto
# 2. Leer el contenido del archivo
# 3. Separara en palabras
# 4. Contar el número total de palabras
# 5. (Opcional) Mostrar las 10 palabras más comunes y su conteo

archivo = input("Ingrese la ruta del archivo: ")

try:
    with open(archivo, 'r', encoding='utf-8') as file:
        contenido = file.read()
except FileNotFoundError:
    print(f"El archivo {archivo} no fue encontrado.")
    exit(1)

# Separar el contenido en palabras
import re

palabras = re.findall(r'\w+', contenido.lower())
total_palabras = len(palabras)
print(f"Total de palabras: {total_palabras}")

from collections import Counter

contador_palabras = Counter(palabras)
mas_comunes = contador_palabras.most_common(10)
print("\nLas 10 palabras más comunes:")
for palabra, conteo in mas_comunes:
    print(f"{palabra}: {conteo}")