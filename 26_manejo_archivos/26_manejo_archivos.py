# open(nombre, modo)

# R read(lectura)
# W write(escritura) va sobreescribir lo que esta en el archivo
# X (Crea archivo nuevo)

# Primera forma
try:
    f = open("archivo.txt", "r")
    print(f.readline()) # Permite leer la primera linea
    f.close
except FileNotFoundError:
    open("archivo.txt", "x")
    print("No se ha encontrado el archivo")

print("---------------------------------------------------------")

# --------------------------------------------------------------
# Segunda forma de abrir y cerrar el archivo
try:
    with open("archivo.txt", "r") as f:
        print(f.readline())
        print(f.readline())
except:
    print("No se ha encontrado el archivo")


try:
    with open("archivo.txt", "a") as f:
        f.write("\n") # Permite reliazar un salto de linea
        f.write("Hola mundo desde write en el with")
    with open("archivo.txt", "r") as f:
        print(f.read())
except:
    print("No se ha encontrado el archivo")