from pathlib import Path

ruta = Path(__file__).with_name("mbox.txt")

cuenta = 0
with ruta.open() as xfile:
    for linea in xfile:
        linea = linea.rstrip( )
        if linea.startswith('From:'):
            print(linea)