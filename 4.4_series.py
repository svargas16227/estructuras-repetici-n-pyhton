def series():
    num = int(input("Ingrese la cantidad de términos: "))

    contador = 0
    termino = 1

    while contador < num:
        print(termino, end="")

        if contador < num - 1:
            print(", ", end="")

        termino = termino + 2
        contador = contador + 1

    print()

series()