# man_archivo = open('mbox-short.txt')
# contador = 0
# for linea in man_archivo:
#     contador = contador +1
# print('Contador de líneas:', contador)

# manejador_archivo = open('mbox-short.txt')
# inp = manejador_archivo.read()
# print(len(inp))
# print(inp[:20])

#Por ejemplo, si queremos leer un archivo y solamente imprimir 
# las líneas que comienzan con el prefijo “From:”, 
# podríamos usar el método de cadenas startswith 
# para seleccionar solo aquellas líneas con el prefijo deseado:

man_a = open('mbox-short.txt')
contador = 0
for linea in man_a:
    if linea.startswith('From:'):
        print(linea)
        
# man_a = open('mbox-short.txt')
# for linea in man_a:
#     linea = linea.rstrip()
#     if linea.startswith('From:'):
#         print(linea)

# man_a = open('mbox-short.txt')
# for linea in man_a:
#     linea = linea.rstrip()
#     # Ignorar 'líneas que no nos interesan'
#     if not linea.startswith('From:'):
#         continue
#     # Procesar la línea que nos 'interesa'
#     print(linea)

man_a = open('mbox-short.txt')
# for linea in man_a:
#     linea = linea.rstrip()
#     # Ignorar 'líneas que no nos interesan'
#     if not linea.startswith('From:'):
#         continue
#     # Procesar la línea que nos 'interesa'
#     print(linea)

# man_a = open('mbox-short.txt')
# for linea in man_a:
#     linea = linea.rstrip()
#     if linea.find('@uct.ac.za') == -1: continue
#     print(linea)

# nombre_archivo = input('Ingresa un nombre de archivo: ')
# try:
#     man_a = open(nombre_archivo)
# except:
#     print('No se puede abrir el archivo:', nombre_archivo)
#     exit()
# contador = 0
# for linea in man_a :
#     if linea.startswith('Subject:'):
#         contador = contador +1
# print('Hay', contador, 'lineas de asunto (subject) en', nombre_archivo)