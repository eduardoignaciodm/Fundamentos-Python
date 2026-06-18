from menu import mostrar_menu
from pedidos import pedir_cafe
from historial import ver_historial
def main():
    while True:
        mostrar_menu()
        option = input("Seleccion una opcion: ")

        if option == "1":
            pedir_cafe()
        
        elif option == "2":
            ver_historial()
            
        elif option == "3":
            print("\n Muchas gracias por tomar nuestros riquisimos cafes")
            break
        else:
            print("Opción invalida, por favor indique una de las opciones sugeridas")

if __name__ == "__main__":
    main()