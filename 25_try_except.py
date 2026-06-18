# try: ejecuta un error que podria fallar
# except: si ocurre error, lo captura y ejecuta una alternativa en vez de que el programa se ROMPA
# Tanto try y except se debe usar de forma consciente sabiendo que errores puede ocurrir

try:
    numero = 4 / 0
except ZeroDivisionError:
    print("No puede dividirse entre cero")

try:
    print(x)
except NameError:
    print("Esta variable no ha sido definida")
finally:
    print("Esto sera ejecutado siendo exitoso o no el bloque")