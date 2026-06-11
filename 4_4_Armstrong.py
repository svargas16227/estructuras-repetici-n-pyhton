def armstrong():
    numero = int(input("Escriba el número a analizar: "))

    contadorCifras = 0
    copiaNumero = numero
    while copiaNumero > 0:
        cifra = copiaNumero % 10
        copiaNumero = copiaNumero // 10
        contadorCifras = contadorCifras + 1

    sumaCifras = 0
    copiaNumero = numero
    while copiaNumero > 0:
        cifra = copiaNumero % 10
        copiaNumero = copiaNumero // 10
        sumaCifras = sumaCifras + cifra ** contadorCifras

    if numero == sumaCifras:
        print(numero, "es un número de Armstrong")
    else:
        print(numero, "no es un número de Armstrong.")

armstrong()