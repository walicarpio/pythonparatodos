# 6.5 Escriba el código utilizando find() y rebanado de cadenas 
# (consulte la sección 6.10) para extraer el número al final de la línea de abajo. 
# Convierta el valor extraído en un número de coma flotante e imprímalo.

text = "X-DSPAM-Confidence:    0.8475"
encuentra = text.find(':')
print(encuentra)
pieza = text[encuentra+1:]
numero = pieza.lstrip()
print(numero)
float = float(numero)
print(float)
