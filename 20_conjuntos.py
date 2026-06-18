# Conjuntos (set): Coleccion no ordenada de elemenots unicos (no se puede acceder por indice)


frutas = {"Manzana", "Naranja", "Mandarina", "Naranja"}
print(frutas)
print(type(frutas))
print(len(frutas))

print("Mandarina" in frutas)
print("Pera" not in frutas)

# Agregar elementos
#add
frutas.add("Pera")
print(frutas)

#update
frutasTropicales = {"Piña", "Mango"}
frutas.update(frutasTropicales) # Update permite agregar listas, tuplas, diccionarios
print(frutas)

# Eliminar elementos
#remove
# Si el elemento a eliminar no existe nos dara un aviso de error
frutas.remove("Mango")
print(frutas)

#discard
# Una aclaracion si el elemnto no exite dentro del conjunto no alertara acerca de ese error
frutas.discard("Nanranja")
print(frutas)

#pop
# Eliminara un elemento del conjunto de manera aleatoria
frutas.pop()
print(frutas)

#clear
# vacia por completo el conjunto 
frutas.clear()
print(frutas)
"""
conjuntos = {"Python", 2, True}
print(type(conjuntos))
print(conjuntos)

for item in conjuntos:
    print(item)
"""

# Operaciones entre conjuntos
a = {'a', 'b', 'c'}
b = {'c', 'd', 'e'}

# Union
c = a.union(b)
print(c)

# Interseccion
i = a.intersection(b)
print(i)

# a - b diferencia
d = a. difference(b)
print(d)
