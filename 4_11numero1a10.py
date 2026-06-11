def numero1a10():
    limite = int(input("Ingrese el número límite: "))
    numero = 1

    while True:
        print(numero)
        numero = numero + 1

        if numero > limite:
            break

numero1a10()