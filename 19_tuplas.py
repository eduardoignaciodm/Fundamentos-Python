# Tuplas: Colección ordenada e inmutable que permiten duplicados

# Indice          0           1          2      3
tecnologias = ("Python", "Javascript", "Go", "Python")
print(tecnologias)
print(tecnologias[1])

print(len(tecnologias))
print(type(tecnologias))

fruta = ("Manzana", ) # Para que lo identifique como tupla hay que colocarle un coma
print(type(fruta))

tupla = (1, True, "Python")
print(type(tupla))
print(tupla)

# Desempaquetar una tupla

x,y,z = tupla
print(x)
print(y)
print(z) # Cada variable tomara el valor correspondiente de la tupla~

tupla1 = (1, 2, 3)
tupla2 = (3, 4, 5)
tupla3 = tupla1 + tupla2
print(tupla3)

tupla = (1, True, "Python")
print(tupla * 2)

for item in tupla:
    print(item)

# ------------------------------------------------------------------

tuplaAmodificar = ("Python", "Javascript", "Go")
listaComodin = list(tuplaAmodificar)
print(listaComodin)

listaComodin.append("ReactJS")
tuplaAmodificar = tuple(listaComodin)
print(tuplaAmodificar)