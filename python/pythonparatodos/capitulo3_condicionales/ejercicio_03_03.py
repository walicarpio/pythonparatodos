numero = float(input('Introduzca una puntuación entre 0.0 y 1.0: '))
if numero >= 1.1:
    print('Puntuación incorrecta')
elif numero >= 0.9 :
    print('A') 
elif numero >= 0.8 :
    print('B') 
elif numero >= 0.7 :
    print('C')
elif numero >= 0.6 :
    print('D')
elif numero < 0.6 :
    print('F')
else :
    print('Puntuación incorrecta')