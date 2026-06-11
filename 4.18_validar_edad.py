def validarEdad():
    nombre = input("Ingrese su nombre: ")

    edad_min = int(input("Ingrese la edad mínima permitida: "))
    edad_max = int(input("Ingrese la edad máxima permitida: "))

    while True:
        edad = int(input(f"Ingrese su edad (entre {edad_min} y {edad_max}): "))

        if edad < edad_min or edad > edad_max:
            print("Edad no válida. Intente nuevamente.")

        if edad >= edad_min and edad <= edad_max:
            break

    print("Registro completado.")
    print("Nombre:", nombre)
    print("Edad:", edad)

validarEdad()