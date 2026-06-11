def validarCaracter():
    opcion1 = input("Ingrese la primera letra válida: ")
    opcion2 = input("Ingrese la segunda letra válida: ")

    while True:
        letra = input(f"Ingrese una letra ({opcion1} o {opcion2}): ")

        if letra != opcion1 and letra != opcion2:
            print("Letra no válida. Intente nuevamente.")

        if letra == opcion1 or letra == opcion2:
            break

    print("Letra válida ingresada:", letra)

validarCaracter()