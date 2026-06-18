palabra = "Python"

for letra in palabra:
    print(letra)
adjetivos = ["Rica", "Deliciosa"]
frutas = ["manzana", "naranja", "kiwi"]

for adjetivo in adjetivos:
    for fruta in frutas:
        print(adjetivo, fruta)

for fruta in frutas:
    for adjetivo in adjetivos:
        print(adjetivo, fruta)

"""
for fruta in frutas:
    if fruta == "naranja":
        break
    print(fruta)

for fruta in frutas:
    if fruta == "naranja":
        continue
    print(fruta)
else:
    print("El bucle for ya culmino")

#####################################
print("##########################")

# Range
# Comienza en el cero y termina y termina en el numero que asignemos sin incluirlo

# for i in range(10):
#    print(i)

#for i in range(3, 7):
#    print(i)

for i in range (2, 10, 2):
    print(i)
"""