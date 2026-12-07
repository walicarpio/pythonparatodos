# Reescribe el programa de cálculo del salario, con tarifa-y-media para las horas extras, 
# y crea una función llamada calculo_salario que reciba dos parámetros (horas y tarifa).

def computepay(horas, tarifa) :
    if horas > 40 :
        salario = (40 * tarifa) + ((horas - 40) * (tarifa * 1.5))
    else :
        salario = horas * tarifa
    return salario

horas = float(input("Ingresa las horas trabajadas: "))
tarifa = float(input('Ingresa la tarifa por hora: '))
salario = computepay(horas, tarifa)
print('El salario es:', salario)