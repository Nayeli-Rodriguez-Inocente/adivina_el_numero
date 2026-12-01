import random
MINIMO = 1
MAXIMO = 10
intentos = 0
numero_azar = random.randint(MINIMO, MAXIMO)

while True:
    intento_usuario = int(input("Introduce un numero:"))
    intentos += 1
    if intento_usuario > numero_azar:
            print("Te has pasado! El numero es mas pequeño que " + str(intento_usuario))
    elif intento_usuario < numero_azar:
            print("Te has quedado corto! El numero es mas grande que " + str(intento_usuario))
    else:
        print("Has acertado!")
        print("Has acertado en " + str(intentos)+" intentos")
        break
