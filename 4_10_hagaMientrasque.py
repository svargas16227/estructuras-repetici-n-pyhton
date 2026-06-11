def hagaMientrasque():
    clave_correcta = input("Defina la contraseña correcta: ")

    while True:
        clave = input("Ingrese la contraseña: ")

        if clave != clave_correcta:
            print("Contraseña incorrecta")

        if clave == clave_correcta:
            break

    print("Acceso permitido")

hagaMientrasque()