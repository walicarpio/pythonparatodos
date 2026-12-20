# quesos = ['Cheddar', 'Edam', 'Gouda']

# for queso in quesos :
#     print(queso)

numlist = list()

while True :
    ingresa_numero = input('Ingresa un numero: ')
    if ingresa_numero == 'fin': break
    valor = float(ingresa_numero)
    numlist.append(valor)
    
average = sum(numlist) / len(numlist)
print('Average:', average)    
        