fh = open('mbox-short.txt')
print(fh)

for linea in fh :
    ly = linea.rstrip()
    print(ly.upper())