def validarCadena():
    opcion1 = input("Ingrese la primera opción válida: ")
    opcion2 = input("Ingrese la segunda opción válida: ")

    while True:
        color = input(f"Ingrese un color ({opcion1} o {opcion2}): ")

        if color != opcion1 and color != opcion2:
            print("Color no válido. Intente nuevamente.")

        if color == opcion1 or color == opcion2:
            break

    print("Color válido ingresado:", color)

validarCadena()