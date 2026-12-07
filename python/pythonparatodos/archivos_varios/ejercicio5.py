maximo = None
minimo = None

while True:
    numero = input('Ingrese un número: ')
    if numero == 'hecho':
        break
    try:
        numero = int(numero)
    except:
        print('Invalid input')
        continue
    if maximo is None or numero > maximo:
        maximo = numero
    if minimo is None or numero < minimo:
        minimo = numero
        
print('Maximum is', maximo)
print('Minimum is', minimo)