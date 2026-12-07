#sumando la cantidad de elementos del listado. Esto lo hace len()
contador = 0
for valor in [3, 41, 12, 9, 74, 15]:
    contador = contador + 1
print('Num. elementos: ', contador)

#sumando el valor de todos los elementos. Esto lo hace sum()
total = 0
for valor in [3, 41, 12, 9, 74, 15]:
    total = total + valor
print('Total: ', total)

cantidad = 0
suma = 0

for valor in [3, 41, 12, 9, 74, 15] :
    cantidad = cantidad + 1
    suma = suma + valor
    print(cantidad, valor, suma)
    
print(cantidad, suma, suma / cantidad, )