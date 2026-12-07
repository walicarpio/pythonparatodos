# Reescribe el programa del salario usando try y except, 
# de modo que el programa sea capaz de gestionar entradas no numéricas con elegancia, 
# mostrando un mensaje y saliendo del programa. 
# A continuación se muestran dos ejecuciones del programa:

try :
    horas = float(input("Ingresa las horas trabajadas: "))
    tarifa = float(input('Ingresa la tarifa por hora: '))
except:
    print('Error, por favor ingresa un número válido.')
    quit()

if horas > 40 :
    salario = (40 * tarifa) + ((horas - 40) * (tarifa * 1.5))
    
else :
    salario = horas * tarifa
    print('El salario es:', salario)