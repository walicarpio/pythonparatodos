cadena = input('ingresa una palabra :')
elige_letra = input('elije una letra: ')

def cuenta (cadena, elige_letra):
   contador = 0
   for letra in cadena:
       if letra == elige_letra:
            contador = contador + 1
            return contador


resultado = cuenta(cadena, elige_letra)
print(resultado)


    
