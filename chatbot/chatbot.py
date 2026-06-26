import os

# Función para buscar un empleado por su legajo
def buscar_empleado(legajo):
    
    ruta = os.path.join(os.path.dirname(__file__), "empleados.txt")
    archivo = open(ruta, "r", encoding="utf-8")

    
    for linea in archivo:

        
        datos = linea.strip().split(";")

        
        if datos[0] == legajo:
            archivo.close()
            return datos

    archivo.close()

    # Si no existe el legajo
    return None


# Función para actualizar los días disponibles
def actualizar_dias(legajo, nuevos_dias):

    
    archivo = open("empleados.txt", "r", encoding="utf-8")
    lineas = archivo.readlines()
    archivo.close()

    
    archivo = open("empleados.txt", "w", encoding="utf-8")

    for linea in lineas:

        datos = linea.strip().split(";")

        
        if datos[0] == legajo:
            archivo.write(f"{datos[0]};{datos[1]};{nuevos_dias}\n")
        else:
            archivo.write(linea)

    archivo.close()


# Menú principal
while True:

    print("\n==============================")
    print(" SOLICITUD DE VACACIONES\n" \
    "        Chat bot ")
    print("==============================")
    print("1. Solicitar vacaciones")
    print("2. Consultar días disponibles")
    print("3. Salir")

    opcion = input("\nSeleccione una opción: ").strip()

    
    if opcion == "1":

        legajo = input("\nIngrese su legajo: ")

        empleado = buscar_empleado(legajo)

        if empleado:

            print(f"\nBienvenido/a {empleado[1].title()}")
            print(f"Días disponibles: {empleado[2]}")

            
            while True:

                try:

                    dias_solicitados = int(input("¿Cuántos días desea solicitar?: "))

                    if dias_solicitados <= 0:
                        print("Debe ingresar un número mayor que cero.")
                    else:
                        break

                except ValueError:
                    print("Debe ingresar un número.")

            dias_disponibles = int(empleado[2])

            
            if dias_solicitados <= dias_disponibles:

                nuevos_dias = dias_disponibles - dias_solicitados

                actualizar_dias(legajo, nuevos_dias)

                print("\nSu solicitud fue aprobada correctamente.")
                print(f"Le quedan {nuevos_dias} días disponibles.")

            else:

                print("\nSu solicitud ha sido rechazada.")
                print("No posee días suficientes.")

        else:

            print("\nLegajo inexistente.")

    
    elif opcion == "2":

        legajo = input("\nIngrese su legajo: ").strip()

        empleado = buscar_empleado(legajo)

        if empleado:

            print(f"\nEmpleado: {empleado[1]}")
            print(f"Días disponibles: {empleado[2]}")

        else:

            print("\nLegajo inexistente.")

    
    elif opcion == "3":

        print("\nGracias por utilizar el chatbot.")
        break

    # Si el usuario ingresa una opción incorrecta
    else:

        print("\nOpción incorrecta.")