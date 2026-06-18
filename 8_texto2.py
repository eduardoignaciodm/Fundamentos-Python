# IND    01234
texto = 'Este es un texto'
print(texto[0])
print(texto[4])

# Slicing: Es un técnica rápida y concisa de extraer una porción de una secuencia como (listas, cadenas de texto, tuplas, etc).
print(texto[0:4])
print(texto[0:15]) 
# Para el slicing hay contar uno más es decir que si el texto tenia 15 caracteres para que se vea todo
# el texto debemos contar un numero superior osea 16
print(texto[0:16])
print(texto[:16])
print(texto[5:])
print(texto[5:-2])

# Reemplazar texto en una cadena
curso = "Este es un curso de Javascript, Javascript"
print(curso.replace('Javascript', 'Python'))

# Dividir un texto
textoDividido = texto.split(" ")
print(textoDividido) # El output es un texto dividido entre los espacios

# Normalización
texto2 = 'Este texto tiene MAYUSCULAS y minusculas y necesito encontrar ciertas palabras'
print("mayusculas".lower() in texto2.lower())