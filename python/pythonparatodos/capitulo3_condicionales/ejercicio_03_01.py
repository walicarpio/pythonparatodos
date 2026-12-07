# Reescribe el programa del cálculo del salario para darle al empleado 1.5 veces 
# la tarifa horaria para todas las horas trabajadas que excedan de 40.

horas = float(input("Ingresa las horas trabajadas: "))
tarifa = float(input('Ingresa la tarifa por hora: '))
if horas > 40 :
    salario = (40 * tarifa) + ((horas - 40) * (tarifa * 1.5))
    
else :
    salario = horas * tarifa
print('El salario es:', salario)
