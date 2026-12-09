archivo = input('Ingresa un nombre de archivo: ')
archivo_dos = open(archivo)
for linea in archivo_dos :
    linea = linea.rstrip()

    print(linea.upper())