#CotizadorSimple o algo asi

print("Bienvenido a Cotizador Lotzo!")
print("Menu de operaciones:")
print("1. Calcular total con IVA")
print("2. Calcular total con descuento + IVA")
print("3. Calcular precio unitario dado un total y cantidad")
print("4. Salir")

opcion = input("Elija una operación: ")

if opcion == "1":
    precio = input("Ingrese el precio del producto: ")

    iva = float(precio) * 0.16

    precioFinal = float(precio) + iva
    print("El precio + IVA es: ", precioFinal, "$")
elif opcion == "2":
    precio = input("Ingrese el precio del producto: ")
    descuento = "nulo"
    print("Menu de descuentos:")
    print("1. VERANO 10%")
    print("2. SALDOS 35%")
    print("3. BBVA 5%")
    print("4. BANORTE 25%")

    descOpcion = input("Ingrese el tipo de descuento: ")

    if descOpcion == "1":
        descuento = 1 - 0.1
    elif descOpcion == "2":
        descuento = 1 - 0.35
    elif descOpcion == "3":
        descuento = 1 - 0.05
    elif descOpcion == "4":
        descuento = 1 - 0.25
    else:
        descuento = 1
        print("Descuento no detectado, anulado.")

    
    precioDescuento = float(precio) * descuento
    iva = precioDescuento * 0.16
    precioFinal = precioDescuento + iva
    print("El precio + IVA es: ", precioFinal, "$")
elif opcion == "3":
    total = input("Ingrese el total: ")
    cantidad = input("Ingresar la cantidad: ")

    resultado = float(total) / float(cantidad)

    print("El precio unitario es: ", format(resultado, '.2f'), "$")
elif opcion == "4":
    print("Se ha seleccionado salir, cerrando...")
else:
    print("Opción no valida, apagando...")