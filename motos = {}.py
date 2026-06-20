import os

motos = {}
carros = {}

contador_motos = 0
contador_carros = 0

total_motos = 0
total_carros = 0


motos_menor_4000 = 0
motos_4000_5000 = 0
motos_mayor_5000 = 0

def borrar_con():
    os.system("cls")

while True:
    borrar_con()

    print("|====== LAVADERO ============|")
    print("|1. Registrar motos          |")
    print("|2. Registrar carros         |")
    print("|3. Liquidación trabajador   |")
    print("|4. Reporte motos por precio |")
    print("|5. Salir                    |")
    print("|============================|")

    opcion = input("Digite una opción: ")

    if opcion == "1":
        borrar_con()

        while True:
            contador_motos += 1

            precio = float(input("Digite el valor del lavado de la moto: "))

            motos[contador_motos] = {
                "precio": precio
            }

            total_motos += precio

            if precio < 4000:
                motos_menor_4000 += 1
            elif precio <= 5000:
                motos_4000_5000 += 1
            else:
                motos_mayor_5000 += 1

            print("Moto registrada correctamente")

            otro = input("¿Desea registrar otra moto? (si/no): ")
            if otro.lower() != "si":
                break

    elif opcion == "2":
        borrar_con()

        while True:
            contador_carros += 1

            precio = float(input("Digite el valor del lavado del carro: "))

            carros[contador_carros] = {
                "precio": precio
            }

            total_carros += precio

            print("Carro registrado correctamente")

            otro = input("¿Desea registrar otro carro? (si/no): ")
            if otro.lower() != "si":
                break

    elif opcion == "3":
        borrar_con()

        total_producido = total_motos + total_carros
        liquidacion = total_producido * 0.40

        print("===== LIQUIDACIÓN =====")
        print("Motos registradas:", contador_motos)
        print("Carros registrados:", contador_carros)
        print("Total producido:", total_producido)
        print("Pago del trabajador (40%):", liquidacion)

        input("\nPresione Enter para continuar...")

    
    elif opcion == "4":
        borrar_con()

        print("===== REPORTE DE MOTOS =====")
        print("Menores de $4000:",  motos_menor_4000)
        print("motos de $5000:", motos_4000_5000)
        print("Mayores de $5000:", motos_mayor_5000)

        input("\nPresione Enter para continuar...")

    # SALIR
    elif opcion == "5":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida")
        input("Presione Enter para continuar...")