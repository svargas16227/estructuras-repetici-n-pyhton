def cifrasNumero():
    numero = int(input("Ingrese un número entero: "))

    if numero > 0:
        copiaNumero = numero
        contadorCifras = 0
        sumaCifras = 0

        while copiaNumero > 0:
            cifra = copiaNumero % 10
            copiaNumero = copiaNumero // 10

            sumaCifras = sumaCifras + cifra
            contadorCifras = contadorCifras + 1

        print("La cantidad de cifras de", numero, "es:", contadorCifras)
        print("La suma de las cifras es:", sumaCifras)
    else:
        print("El número no es positivo")
    
cifrasNumero()