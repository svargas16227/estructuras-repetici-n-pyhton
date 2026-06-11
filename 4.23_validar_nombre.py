def validarNombre():
    while True:
        nombre = input("Ingrese su nombre: ")

        if len(nombre) == 0:
            print("No puede dejar el nombre vacío.")

        if len(nombre) > 0:
            break

    print("Nombre registrado:", nombre)

validarNombre()