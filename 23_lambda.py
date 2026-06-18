# lambda: Es una función pequeña y anonima que puede tener muchos argumentos pero solo una expresión

# Sintaxis lambda argumentos: expresion 

# x = lambda a: a + 10
# print(x(5))

def mifuncion(n):
    return lambda a: a * n

duplicador = mifuncion(2)
triplicador = mifuncion(3)
quintuplicador = mifuncion(5)

print(duplicador(5))
print(triplicador(5))
print(quintuplicador(5))