#__CajeroAutomatico__
#
# Aclaración: Utilize funciónes definidas para realizar
# la jerarquía del proceso similar a un cajero,
# me dí cuenta muy tarde que no teniamos que usar mas que solo else y ifs
# y no tengo el tiempo suficiente para rehacer todo el codigo de nuevo
#
# Solo este codigo contiene funciones, los demas no.

import time #Para detener el codigo en un tiempo determinado

Balance = 2000 #Saldo predefinido

#Sección de operaciones (alias funciones definidas)

def operacionMenu(Balance):
    print()
    print("¿Qué operación desea realizar?")
    print("1. Consultar saldo")
    print("2. Retirar saldo")
    print("3. Depositar saldo")
    print("4. Salír")

    operacion = input("Eliga la operación desada: ")

    if operacion == "1":
        consultarSaldo(Balance)
    elif operacion == "2":
        retirarSaldo(Balance)
    elif operacion == "3":
        depositarSaldo(Balance)
    elif operacion == "4":
        print("Gracias por usar BancoZac.")
        time.sleep(1)
        print("Que tenga un boníto día!")
    else:
        print("ERROR: Operación no valida.")
        print("Elija solo las opciones mostradas.")
        time.sleep(2)
        operacionMenu(Balance)

def preguntaOp(Balance):
    print()
    print("¿Desea realizar alguna operación mas?")
    print("1. Sí")
    print("2. No")

    opcion = input("Ingrese su opción: ")

    if opcion == "1":
        operacionMenu(Balance)
    elif opcion == "2":
        print("Gracias por usar BancoZac.")
        time.sleep(1)
        print("Que tenga un boníto día!")
    else:
        print("Opción no valida, por favor, elija entre 1 y 2.")
        time.sleep(1)
        preguntaOp(Balance)
        

def consultarSaldo(Balance):
    print()
    print("Usted tiene $", Balance, " de saldo.")
    time.sleep(2)
    print()
    preguntaOp(Balance)

def retirarSaldo(Balance):
    print()
    print("¿Cuánto desea retirar?")
    print('Escriba "C" para cancelar su retiro.')
    print()

    Monto = input("Ingrese el monto deseado: ")

    if Monto == "C" or Monto == "c":
        print("Se ha cancelado la operación...")
        time.sleep(2)
        preguntaOp(Balance)
    else:
        if float(Monto):
            if float(Monto) > 0:
                if float(Monto) > Balance:
                    print("ERROR: No tiene dinero suficiente, por favor, intente de nuevo.")
                    time.sleep(2)
                    retirarSaldo(Balance)
                else:
                    Balance -= float(Monto)
                    print("Se ha retirado $", Monto, "de su cuenta.")
                    time.sleep(1)
                    preguntaOp(Balance)
            else:
                print("ERROR: Monto invalido, por favor, ingrese un número mayor a 0.")
                time.sleep(2)
                retirarSaldo(Balance)
        else:
            print("ERROR: Monto invalido, por favor, ingrese un número mayor a 0.")
            time.sleep(2)
            retirarSaldo(Balance)

def depositarSaldo(Balance):
    print()
    print("¿Cuánto desea depositar?")
    print('Escriba "C" para cancelar su deposito.')
    print()

    Monto = input("Ingrese el monto deseado: ")

    if Monto == "C" or Monto == "c":
        print("Se ha cancelado la operación...")
        time.sleep(2)
        preguntaOp(Balance)
    else:
        if float(Monto):
            if float(Monto) > 0:
                if float(Monto) < 100000:
                    Balance += float(Monto)
                    print("Se ha depositado $", Monto, "a su cuenta.")
                    time.sleep(1)
                    preguntaOp(Balance)
                else:
                    print("ERROR: No se puede depositar mas de $100,000")
                    time.sleep(1)
                    print("Intente otra vez.")
                    time.sleep(1)
                    depositarSaldo(Balance)
            else:
                print("ERROR: Monto invalido, por favor, ingrese un número mayor a 0.")
                time.sleep(2)
                depositarSaldo(Balance)
        else:
            print("ERROR: Monto invalido, por favor, ingrese un número mayor a 0.")
            time.sleep(2)
            depositarSaldo(Balance)

#Fín de la sección de operaciones

print("Bienvenid@ a BancoZac, el banco estatal de Zacatecas!")
operacionMenu(Balance)
