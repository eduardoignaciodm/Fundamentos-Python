dia = int(input("Ingrese el dia de la semana: "))

match dia:
    case 1:
        print("Ho es Lunes")
    case 2:
        print("Es martes")
    case 3:
        print("Es miercoles")
    case _:
        print("No coincide con ninguno de los casos anteriores")