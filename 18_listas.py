# Listas: las listas son ordenadas, modificables y permiten valores duplicados
'''
# Indice      0           1          2
frutas = ['Manzana', 'Naranja', 'Mandarina', 'Naranja']
print(frutas)
print(type(frutas))

print(frutas[1])
print(frutas[2])

# Modificar el indice 1 (Naranja)
frutas[1] = 'Banana'
print(frutas[1])
print(frutas)

# -----------------------------------------
lista = ['Eduardo Diaz', 10, True]
print(lista)
print(type(lista))

print(len(lista))
print(len(frutas))

# ------------------------------------------
print(frutas[0:2])
print(frutas[2:])

# ------------------------------------------
# Consultas
if "Manzana" in frutas:
    print("Manzana esta dentro de la lista frutas")
'''
# Indice        0          1           2
vehiculos = ['auto', 'motocicleta', 'avión']
# Métodos
# append (agrega un elmento al final de la lista)
vehiculos.append('barco')
print(vehiculos)

# Insert (agrega un elemento en una posicion especifica del indice)
vehiculos.insert(1, 'bicicleta')
print(vehiculos)

# Remove (elimina elementos segun el nombre indicado)
vehiculos.remove('auto')
print(vehiculos)

# pop (Remueve lementos segun el indice)
vehiculos.pop(1)
print(vehiculos)

# sort (ordena alfabeticamente los elementos)
vehiculos.sort()
print(vehiculos)

# Reverse (ordena alfabeticamente los elementos pero de forma inversa)
vehiculos.reverse()
print(vehiculos)

# Unir listas
coleccion_1 = [1, 2, 3]
coleccion_2 = [4, 5, 6]

coleccion3 = coleccion_1 + coleccion_2
print(coleccion3)

coleccion_1.extend(coleccion_2) # Extend permite modificar y agregar elementos en su misma lista
print(coleccion_1)