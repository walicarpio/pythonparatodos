# Variables son espacios que se reservan en memoria para almacenar datos. 

# Para crear una variable, simplemente asignamos un valor a un nombre
nombre = "Juan"
edad = 30
altura = 1.75
es_estudiante = True

a = 5
b = 8
c = a + b  # c ahora tiene el valor de 13
print(c)  # Imprime 13

# las variables pueden cambiar su valor a lo largo del programa
nombre = "Pedro"  # Ahora la variable nombre tiene el valor "Pedro" 

# se declaran con un nombre que puede contener letras, números y guiones bajos, pero no pueden comenzar con un número.
nombre
# se definen con un nombre que sea descriptivo y que indique el tipo de dato que almacena. 
# Por ejemplo, si queremos almacenar la edad de una persona, 
# podemos usar el nombre "edad" para la variable.
edad = 30  # edad es un entero

# las variables se pueden concatenar con el operador +, 
# pero solo si son del mismo tipo de dato.
nombre = "Juan"
apellido = "Pérez"
bienvenida = "Hola " + nombre + " " + apellido
# los caracteres " " generan un espacio y se concatena con +
print(bienvenida)  # Imprime "Hola Juan Pérez"

#otra forma de concatenar es usando f-strings, que permiten insertar variables dentro de una cadena de texto.

nombre = "Juan"
apellido = "Pérez"
bienvenida= f"Hola {nombre} {apellido} ¿Cómo estás?"
print(bienvenida)

# operadores de pertenencia: in y not in
# in: devuelve True si el valor está en la secuencia, False si no lo está
nombre = "Juan"
print("J" in nombre)  # Imprime True
print("j" in nombre)  # Imprime False
# not in: devuelve True si el valor no está en la secuencia, False si lo está
print("J" not in nombre)  # Imprime False
print("j" not in nombre)  # Imprime True   
