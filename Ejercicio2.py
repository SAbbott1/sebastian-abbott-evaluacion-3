#Ejercicio2_Sebastian_Abbott

cap_maxima = 50
hab_disp = 50
historial = 0

print("¡Bienvenido al sistema de gestion de habitaciones del Hotel Estelar!")

while True:
    print(''' ===MENU PRINCIPAL===
            1. Habitaciones disponibles
            2. Realizar check-in
            3. Realizar check-out
            4. Historial de ocupaciones
            5. Salir ''')

    opcion = input("Ingrese una opcion del 1-5")
    if opcion == 1:
            print(f"Hay {hab_disp} habitaciones disponibles.") 
    break
    

    elif opcion == 2:
        while True:
            try:
                cant = int(input("Ingrese cuantas habitaciones desea reservar: ")
                if cant <= 0:
                    print("La cantidad debe ser mayor a 0.")
                elif cant > hab_disp:
                    print(f"Hay {hab_disp} habitaciones disponibles." )
                else:
                    hab_disp -= cant
                    hab_disp += cant
                    break
            except ValueError:
                print("Ingresa un numero entero positivo.")

            elif opcion == 3:
                while True:
                    try:
                        cant = int(input("Cuantas habitaciones desea hacer check-out.")
                        if cant <= 0:
                            print("La cantidad debe ser mayor a 0")
                        elif hab_disp + cant > cap_maxima:
                            print(f"No es posible hacer check-out de esa cantidad de habitaciones {cap_maxima}")
                        else:
                            hab_disp += cant
                            historial -= cant
                            print("check-out realizado: {cant} habitaciones disponibles: {hab_disp}")
                            break
                    except ValueError:
                        print("Ingrese un numero entero positivo valido.")
            elif opcion == 4:
                print(f"Total de ocupaciones en esta sesion son: {historial}. ")
            elif opcion == 5:
                print("Gracias por utilizar nuestro software, hasta la proxima.")

                
                    
                    
                    
        
        

    
    
