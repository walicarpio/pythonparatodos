ingresa_file = input('Ingresa el nombre del archivo: ')
abre_file = open(ingresa_file)
count = 0


for linea in abre_file :
    linea = linea.rstrip()
    if not linea.startswith ('From ') : continue
    correo = linea.split()
    print(correo[1])
    count = count + 1
    
print("Hay", count, "lineas en el archivo con From como la primer palabra")    
