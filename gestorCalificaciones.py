#GestordeCalificaciones

print("Bienvenido a Gestor de Calificaciones.")
print("Menu de opciones:")
print("1. Calcular promedio")
print("2. Calcular cal. final con ponderaciones")
print("3. Mostrar mayor y menor calificación")
print("4. Verificar si un alumno aprueba o reprueba")
print("5. Salir")

opcion = input("Elija una opción: ")


if opcion == "1":
    cal1 = input("Ingrese la calificación del primer parcial: ")
    cal2 = input("Ingrese la calificación del segundo parcial: ")
    cal3 = input("Ingrese la calificación del tercer parcial: ")

    promedio = (float(cal1) + float(cal2) + float(cal3)) / 3

    print("El promedio de todos los parciales es: ", str(promedio))
elif opcion == "2":
    cal1 = input("Ingrese la calificación del primer parcial: ")
    cal2 = input("Ingrese la calificación del segundo parcial: ")
    cal3 = input("Ingrese la calificación del tercer parcial: ")

    pond1 = input("Ingrese la ponderación del primer parcial (%): ")
    pond2 = input("Ingrese la ponderación del segundo parcial (%): ")
    pond3 = input("Ingrese la ponderación del tercer parcial (%): ")

    promedio = ((float(cal1) * pond1) / 100) + ((float(cal2) * pond2) / 100) + ((float(cal3) * pond3) / 100)

    print("La calificación final es: ", str(promedio))
elif opcion == "3":
    cal1 = input("Ingrese la calificación del primer parcial: ")
    cal2 = input("Ingrese la calificación del segundo parcial: ")
    cal3 = input("Ingrese la calificación del tercer parcial: ")

    if float(cal1) > float(cal2) and float(cal1) > float(cal2):
        print("La calificación mas alta es: ", cal1)
    elif float(cal2) > float(cal1) and float(cal2) > float(cal3):
        print("La calificación mas alta es: ", cal2)
    else:
        print("La calificación mas alta es: ", cal3)

    if float(cal1) < float(cal2) and float(cal1) < float(cal2):
        print("La calificación mas baja es: ", cal1)
    elif float(cal2) < float(cal1) and float(cal2) < float(cal3):
        print("La calificación mas baja es: ", cal2)
    else:
        print("La calificación mas baja es: ", cal3)
elif opcion == "4":
    cal1 = input("Ingrese la calificación del primer parcial: ")
    cal2 = input("Ingrese la calificación del segundo parcial: ")
    cal3 = input("Ingrese la calificación del tercer parcial: ")

    minCal  = input("Ingrese la minima calificación aprobatoria: ")

    promedio = (float(cal1) + float(cal2) + float(cal3)) / 3
    print("El promedio del alumno es: ", promedio)
    if float(promedio) < float(minCal):
        print("El alumno ha reprobado.")
    else:
        print("El alumno ha aprobado.")
elif opcion == "5":
    print("Usted ha elegido salir, adios!")
else:
    print("Opción no valida, saliendo del programa...")
