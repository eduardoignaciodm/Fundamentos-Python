# Funciones: Es un bloque de codigo que se ejecuta cuando solo lo llamamos. Permite organizar y modularizar
# el código (reutilizar)

def saludar(nombre, nacionalidad = "Perú"): # Argumento
    print("Hola", nombre, "de", nacionalidad)

# saludar("Luis", "Brazil")  # Paramentro
# saludar("Maria")
# saludar("Gregorio")

def sumar(a, b):
    return a + b

resultado = sumar(3, 5)
print(resultado)

# CALCULADORA
def operaciones_Matematica(operador, a, b):
    if operador == "+":
        return a + b
    elif operador == "-":
        return a - b
    elif operador == "*":
        return a * b
    elif operador == "/":
        if b == 0:
            return "Error, no se puede dividir entre 0"
        return a / b
    else:
        print("Operacion inválida reintente")

operacion = input("Indique la operacion que va realizar +, -, *, /: ")
numero1 = float(input("Ingrese el primer numero: "))
numero2 = float(input("Ingrese el segundo numero: "))

resultado = operaciones_Matematica(operacion, numero1,numero2)
print("Resultado:", resultado)