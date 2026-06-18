x = 6
y = 5
z = 9

# if: solo se ejecutara si la condición es verdadera

if x > y and x < z:
    print("x es mayor que y pero x es menor que z")
elif x == y:
    print("x es igual a y")
else:
    print("Niguna de las condiciones de arriba son verdaderas")


a = "Python"
b = "Javascript"
c = "Python"

if a == c:
    if a != b:
        print("a es igual a c pero es diferente de b")
else:
    print("a es diferente de b")

e = 10
f = 10

if e == 10:
    pass # Sirve para ignorar la extrcutura if hasta que definamos que comportamiento tendra la condicional