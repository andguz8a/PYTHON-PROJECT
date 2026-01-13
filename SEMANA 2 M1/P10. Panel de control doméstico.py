
luces_encendidas = False
calefaccion_encendida = False
es_noche = False


entrada_valida = False
while not entrada_valida:
    print("s para si / n para no")
    noche = input("¿Es de noche? (s/n): ").lower().strip()

    if noche == "s":
        es_noche = True
        entrada_valida = True
    elif noche == "n":
        es_noche = False
        entrada_valida = True
    else:
        print("Entrada inválida.")


entrada_valida = False
while not entrada_valida:
    temp = input("Ingrese la temperatura actual: ")

    if temp.replace(".", "", 1).isdigit():  # Permite decimales
        temperatura = float(temp)
        entrada_valida = True
    else:
        print("Temperatura inválida. Debe ingresar un número.")


while True:
    print("\n--- PANEL DE CONTROL ---")
    print("1. Encender luces")
    print("2. Activar calefacción")
    print("3. Ver estado")
    print("4. Salir")

    opcion = input("Seleccione una opción: ").strip()

    
    if not opcion.isdigit() or int(opcion) not in (1, 2, 3, 4):
        print("Opción inválida. Debe ingresar un número entre 1 y 4.")
        continue

    opcion = int(opcion)

    
    if opcion == 1:
        if es_noche:
            luces_encendidas = True
            print("Luces encendidas.")
        else:
            print("No se pueden encender las luces de día.")

    
    elif opcion == 2:
        if temperatura < 18 and luces_encendidas:
            calefaccion_encendida = True
            print("Calefacción activada.")
        else:
            print("No es posible activar la calefacción:")
            print("- Temperatura debe ser < 18°C")
            print("- Las luces deben estar encendidas")

    
    elif opcion == 3:
        print("\n--- ESTADO ACTUAL ---")
        print(f"Luces: {'Encendidas' if luces_encendidas else 'Apagadas'}")
        print(f"Calefacción: {'Activa' if calefaccion_encendida else 'Apagada'}")
        print(f"Temperatura: {temperatura}°C")
        print(f"Es de noche: {'Sí' if es_noche else 'No'}")

    
    elif opcion == 4:
        print("Saliendo del sistema...")
        break
