archivo_abierto = open('mbox-short.txt')

for linea in archivo_abierto:
    linea_final = linea.rstrip()
    print(linea_final.upper())