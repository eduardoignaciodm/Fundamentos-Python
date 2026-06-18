print("Hola 'mundo'")

ingles = "I'm Eduardo"
print(ingles)

multiplesLineas = """Hola
Mundo
desde
las 
comillas
triples
"""
print(multiplesLineas)

# Conteo de caracteres de una palabra
palabra = 'Murciélago'
print(len(palabra))

texto = 'Este curso es de fundamentos de Python'
estaIncluido = 'Python' in texto
noestaIncluido = 'Javascript' not in texto
print(estaIncluido)
print(noestaIncluido)

# Convirtiendo el texto en mayuscula
mayúscula = texto.upper()
print(mayúscula)

# Convirtiendo el texto en minuscula
minúscula = texto.lower()
print(minúscula)

# Quitar espacios al comienzo y al final (Limpieza en contraseñas)
espacios = "        Este es el texto           "
sinEspacios = espacios.strip()
print(sinEspacios)