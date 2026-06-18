v = "True"
f = "False"

print(v)
print(f)

print(5 > 3)
print(3 > 5)

# Castear: es la conversion de datos, por ejemplo cambiar un numero a texto
# Una observacion es que no todos los datos se pueden castear

# Boolean :
print(bool("Hola mundo")) # OUTPUT: es verdadero porque tiene contenido
print(bool("")) # Output: saldra False porque no tiene contenido

# CASO VERDADERO (TRUE)
print(bool("abc"))
print(bool(123))
print(bool(["Manzana", "Pera"]))

# CASO FALSO (FALSE)
print(bool(""))
print(bool(0))
print(bool(None))

x = 123.62
print(isinstance(x, int)) # Consulta si la variable x es un entero o no