# def saludo() :
#     return ('Hola')

# print(saludo(), 'Eduardo')
# print(saludo(), 'Consuelo')
# print(saludo(), 'José')

def saludo(lang):
    if lang == 'es' :
        return 'Hola'
    elif lang == 'en' :
        return 'Hello'
    else:
        return 'Bonjour'
print (saludo('en'), 'Eduardo')
print (saludo('es'), 'José')
print (saludo('fr'), 'Consuelo')