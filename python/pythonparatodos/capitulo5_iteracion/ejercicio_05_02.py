# Ejercicio 2: Escribe otro programa que pida una lista de números 
# como la anterior y al final muestre por pantalla el máximo y mínimo de los números, 
# en vez de la media.


# cantidad = 0
# total = 0.0 
# maximo = None
# minimo = None

# while True :
#     ingresa_numero = input('Ingresa un numero: ')
#     if ingresa_numero == 'fin':
#         break
#     try:
#         valor = float(ingresa_numero)
#     except:
#         print('Ingreso inválido')
#         continue
#     cantidad = cantidad + 1
#     total = total + valor

# if maximo is None or valor > maximo :
#         maximo = valor
        
# if minimo is None or valor < minimo:
#         minimo = valor
        
# print('Máximo es: ', maximo)
# print('Minimo es: ', minimo)
# cantidad = 0
# total = 0.0 
# maximo = None
# minimo = None

# while True :
#     ingresa_numero = input('Ingresa un numero: ')
#     if ingresa_numero == 'fin':
#         break
#     try:
#         valor = float(ingresa_numero)
#     except:
#         print('Ingreso inválido')
#         continue
#     cantidad = cantidad + 1
#     total = total + valor

# if maximo is None or valor > maximo :
#         maximo = valor
        
# if minimo is None or valor < minimo:
#         minimo = valor
        
# print('Máximo es: ', maximo)
# print('Minimo es: ', minimo)

maximo = None
minimo = None

while True:
    numero = input('Ingrese un número: ')
    if numero == 'hecho':
        break
    try:
        numero = int(numero)
    except:
        print('Valor inválido')
        continue
    if maximo is None or numero > maximo:
        maximo = numero
    if minimo is None or numero < minimo:
        minimo = numero
        
print('Máximo es', maximo)
print('Mínimo es', minimo)
