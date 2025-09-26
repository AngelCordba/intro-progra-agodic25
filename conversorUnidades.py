#conversorUnidades

print("Bienvenido a Conversor de Unidades.")
print("Menu de operaciones: ")
print("1. Temperatura: Celcius -> Fahrenheit")
print("2. Temperatura: Fahrenheit -> Celcius")
print("3. Longitud: Metros -> Centímetros")
print("4. Longitud: Centímetros -> Metros")
print("5. Masa: Kilogramos -> Gramos")
print("6. Masa: Gramos -> Kilogramos")
print("7. Salir")

opcion = input("Por favor, elija su operación: ")

if opcion == "1":
    print()
    print("Ha seleccionado Celcius a Fahrenheit!")
    num1 = input("Ingrese una temperatura (C): ")

    num2 = float(num1) * (9/5) + 32

    print("La temperatura ", num1, " C es igual a ", str(num2), " F.")
elif opcion == "2":
    print()
    print("Ha seleccionado Fahrenheit a Celcius!")
    num1 = input("Ingrese una temperatura (F): ")

    num2 = float(num1) * (5/9) - 32

    print("La temperatura ", num1, " F es igual a ", str(num2), " C.")
elif opcion == "3":
    print()
    print("Ha seleccionado Metros a Centímetros!")
    num1 = input("Ingrese una longitud (m): ")

    num2 = float(num1) * 100

    print("La longitud ", num1, " m es igual a ", str(num2), " cm.")
elif opcion == "4":
    print()
    print("Ha seleccionado Centímetros a Metros!")
    num1 = input("Ingrese una longitud (cm): ")

    num2 = float(num1) / 100

    print("La longitud ", num1, " cm es igual a ", str(num2), " m.")
elif opcion == "5":
    print()
    print("Ha seleccionado Kilogramos a Gramos!")
    num1 = input("Ingrese una masa (kg): ")

    num2 = float(num1) * 1000

    print("La masa ", num1, " kg es igual a ", str(num2), " g.")
elif opcion == "6":
    print()
    print("Ha seleccionado Gramos a Kilogramos!")
    num1 = input("Ingrese una masa (kg): ")

    num2 = float(num1) / 1000

    print("La masa ", num1, " g es igual a ", str(num2), " kg.")
elif opcion == "7":
    print()
    print("Ha seleccionado salir, adios!")
else:
    print("Opción no detectada, cerrando proceso...")