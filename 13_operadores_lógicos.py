# Operadores de Comparación
x = 5
y = 3
z = 5

print(x == y) # ¿Si es igual? False (es igual igual)
print(x != y) # Si es distinto True (Oh tambien se le puede decir diferente de)
print(x > z) # Es mayor a segunda True
print(x < y) # Es menor False
print(x >= z) # Es mayor o igual True
print(x <= y) # Es menor o igual False

# Operadores lógicos
# AND
# Para que la salida sea True las dos conidciones deben ser True
# Si una de ellas es False entonces el resultado final sera False
print(x > y and y > z) # False

# OR
# Para que la salida sea True solo se necesita que se cumpla cualquiera de las condiciones
# Para que la salida sea False las dos condiciones deben ser False
print(x > y or y > z) # True

# NEGR UN OPERADOR LóGICO
V = True
print(not(V))

f = False
print(not(f))