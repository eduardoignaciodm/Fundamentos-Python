# diccionarios: Coleccion de pares clave: valor (Ordenado a aprtir de python 3.7)
auto = {
    "marca": "Toyota",
    "modelo": "Hilux",
    "año": 2016
}

print(auto)
print(type(auto))

print(auto["marca"])
print(auto.get("marca"))

# SABER SOLO LAS LLAVES O KEYS
print(auto.keys())

# SABER SOLO LOS VALORES
print(auto.values())

if "marca" in auto:
    print("Marca es una de las propiedades de este diccionario")

# Cambiar y añadir datos
auto["año"] = 2024
print(auto)

auto["color"] = "rojo"
print(auto)

auto.update({"año": 2025})
auto.update({"puertas": 4})
print(auto)

auto.update({"año": 2025, "color": "verde"}) # En update las modiciones y elementos lo puedo hacer en un sola linea
print(auto)

"""
# Eliminar
auto.pop("puertas")
print(auto)

auto.popitem() # Elimina el ultimo de la fila del dccionario
print(auto)

auto.clear() # Limpia todo el diccionario
print(auto)

"""


# Recorrer
print("----------------------------")
print(auto)


for k in auto:
    print(k)

print("-----------------------------")

for v in auto.values():
    print(v)

print("-----------------------------")

for k,v in auto.items(): # Recorrer tanto keys y values del diccionario auto con funcion items
    print(k,v)

# Diccionarios anidados
familia = {
    "hijo1" : {
        "nombre": "Pedro" ,
        "edad": 17
    },
    "hijo2" : {
        "nombre": "Alexander",
        "edad": 22
    },
    "hijo3" :{
        "nombre": "Mayckol",
        "edad": 19
    }
}

# Lectura de una propiedad interna del diccionario anidado
print(familia["hijo1"]["nombre"])
print(familia["hijo3"]["edad"])