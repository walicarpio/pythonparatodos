# Ejercicio 3: Escribe un programa para pedirle al usuario el número de horas 
# y la tarifa por hora para calcular el salario bruto.

horas = float(input("Ingresa las horas trabajadas: "))
tarifa = float(input('Ingresa la tarifa por hora: '))
salario = horas * tarifa
print('El salario es:', salario)

#Otra forma de hacerlo es transformar los input en float en la variable de operacion

horas = input("Ingresa las horas trabajadas: ")
tarifa = input('Ingresa la tarifa por hora: ')
salario = float(horas) * float(tarifa)
print('El salario es:', salario)