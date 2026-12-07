# Ejercicio 1: Escribe un programa que lea repetidamente números hasta que el usuario introduzca “fin”. 
# Una vez se haya introducido “fin”, muestra por pantalla el total, la cantidad de números y la media 
# de esos números. 
# Si el usuario introduce cualquier otra cosa que no sea un número, detecta su fallo usando try y except, 
# muestra un mensaje de error y pasa al número siguiente.

cantidad = 0
total = 0.0 

while True :
    ingresa_numero = input('Ingresa un numero: ')
    if ingresa_numero == 'fin':
        break
    try:
        ingresa_numero_flotante = float(ingresa_numero)
    except:
        print('Ingreso inválido')
        continue
    cantidad = cantidad + 1
    total = total + ingresa_numero_flotante
    
print (total, cantidad, total / cantidad)