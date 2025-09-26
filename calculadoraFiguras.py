#from math import * #Nos importamos toda la librería
#from math import sqrt, pi #aquí importamos la función de raíz cuadrada y el valor de pi
from math import pi #importamos solo el valor de la constate pi

print("---- Bienvenida a mi Calculadora de Figuras ---")
print("Menú de figuras:")
print("1. Cubo")
print("2. Prisma")
print("3. Pirámide")
print("4. Cilindro")
print("5. Cono")
print("6. Esfera")

figura = input("Figura (1-6): ")

print("Menú de opciones:")
print("1. Calcular el área")
print("2. Calcular el volumen")
print("3. Calcular ambos")
print("4. Salir")

opcion = input("Opción (1-4): ")

if opcion == "1": #Area
    if figura == "1":
        lado = float(input("Lado (cm): "))
        areaCubo = 6 * lado ** 2
        print(f"El área del cubo es: {areaCubo:.2f}")
    elif figura == "2":
        altura = float(input("Altura (cm): "))
        ladoBase = float(input("Lado de la base (cm): "))

        perimetroBase = ladoBase + ladoBase + ladoBase + ladoBase
        areaBase = ladoBase * ladoBase
        areaPrisma = (perimetroBase * altura) + 2 * areaBase
        print(f"El área del prisma es: {areaPrisma:.2f}")
    elif figura == "3":
        ladoBase1 = float(input("1er lado de la base (cm): "))
        ladoBase2 = float(input("2do lado de la base (cm): "))
        apotema = float(input("Apotema (cm): "))
        altura = float(input("Altura (cm): "))

        areaPiramide = (((ladoBase1*2 + ladoBase2*2) * apotema) / 2) + ladoBase1*ladoBase2
        print(f"El área de la pirámide es: {areaPiramide:.2f}")
    elif figura == "4":
        radio = float(input("Radio de la base (cm): "))
        altura = float(input("Altura (cm): "))

        areaCilindro = (pi * 2) * radio * (altura * radio)
        print(f"El área del cilindro es: {areaCilindro:.2f}")
    elif figura == "5":
        radioBase = float(input("Radio de la base (cm): "))
        altura = float(input("Altura (cm): "))
        generatriz = float(input("Generatriz (cm): "))

        areaCono = pi * radioBase**2 + pi * radioBase * generatriz
        print(f"El área del cono es: {areaCono:.2f}")
    elif figura == "6":
        radio = float(input("Radio (cm): "))

        areaEsfera = 4 * pi * radio**2
        print(f"El área de la esfera es: {areaEsfera:.2f}")
    else:
        print("No conozco esa figura. ")


elif opcion == "2": #Volumen
    if figura == "1":
       lado = float(input("Lado (cm): "))
       volumenCubo = lado**3
       print(f"El volumen del cubo es: {volumenCubo:.2f}") 
    elif figura == "2":
        altura = float(input("Altura (cm): "))
        ladoBase = float(input("Lado de la base (cm): "))

        areaBase = ladoBase * ladoBase
        volumenPrisma = areaBase * altura
        print(f"El volumen del prisma es: {volumenPrisma:.2f}")
    elif figura == "3":
        ladoBase1 = float(input("1er lado de la base (cm): "))
        ladoBase2 = float(input("2do lado de la base (cm): "))
        altura = float(input("Altura (cm): "))

        volumenPiramide = ((ladoBase1*ladoBase2) * altura) / 3
        print(f"El volumen de la pirámide es: {volumenPiramide:.2f}")
    elif figura == "4":
        radio = float(input("Radio de la base (cm): "))
        altura = float(input("Altura (cm): "))

        volumenCilindro = pi * (radio**2) * altura
        print(f"El volumen del cilindro es: {volumenCilindro:.2f}")
    elif figura == "5":
        radioBase = float(input("Radio de la base (cm): "))
        altura = float(input("Altura (cm): "))

        volumenCono = (pi * radioBase**2 * altura) / 3
        print(f"El volumen del cono es: {volumenCono:.2f}")
    elif figura == "6":
        radio = float(input("Radio (cm): "))

        volumenEsfera = 4/3 * pi * radio**3
        print(f"El volumen de la esfera es: {volumenEsfera:.2f}")
    else:
        print("No conozco esa figura. ")


elif opcion == "3": #Ambos
    if figura == "1":
        lado = float(input("Lado (cm): "))
        areaCubo = 6 * lado ** 2
        volumenCubo = lado**3
        print(f"El volumen del cubo es: {volumenCubo:.2}") 
        print(f"El área del cubo es: {areaCubo:.2}")
    elif figura == "2":
        altura = float(input("Altura (cm): "))
        ladoBase = float(input("Lado de la base (cm): "))

        perimetroBase = ladoBase + ladoBase + ladoBase + ladoBase
        areaBase = ladoBase * ladoBase
        areaPrisma = (perimetroBase * altura) + 2 * areaBase
        volumenPrisma = areaBase * altura
        print(f"El volumen del prisma es: {volumenPrisma:.2}")
        print(f"El área del prisma es: {areaPrisma:.2}")
    elif figura == "3":
        ladoBase1 = float(input("1er lado de la base (cm): "))
        ladoBase2 = float(input("2do lado de la base (cm): "))
        apotema = float(input("Apotema (cm): "))
        altura = float(input("Altura (cm): "))

        areaPiramide = (((ladoBase1*2 + ladoBase2*2) * apotema) / 2) + ladoBase1*ladoBase2
        volumenPiramide = ((ladoBase1*ladoBase2) * altura) / 3
        print(f"El volumen de la pirámide es: {volumenPiramide:.2f}")
        print(f"El área de la pirámide es: {areaPiramide:.2f}")
    elif figura == "4":
        radio = float(input("Radio de la base (cm): "))
        altura = float(input("Altura (cm): "))

        areaCilindro = (pi * 2) * radio * (altura * radio)
        volumenCilindro = pi * (radio**2) * altura
        print(f"El volumen del cilindro es: {volumenCilindro:.2f}")
        print(f"El área del cilindro es: {areaCilindro:.2f}")
    elif figura == "5":
        radioBase = float(input("Radio de la base (cm): "))
        altura = float(input("Altura (cm): "))
        generatriz = float(input("Generatriz (cm): "))

        areaCono = pi * radioBase**2 + pi * radioBase * generatriz
        volumenCono = (pi * radioBase**2 * altura) / 3
        print(f"El volumen del cono es: {volumenCono:.2f}")
        print(f"El área del cono es: {areaCono:.2f}")
    elif figura == "6":
        radio = float(input("Radio (cm): "))

        areaEsfera = 4 * pi * radio**2
        volumenEsfera = 4/3 * pi * radio**3
        print(f"El volumen de la esfera es: {volumenEsfera:.2f}")
        print(f"El área de la esfera es: {areaEsfera:.2f}")
    else:
        print("No conozco esa figura. ")
elif opcion == "4": #Salir
    print("Hastal luego =)")
else:
    print("Opción incorrecta, adiós. =D")