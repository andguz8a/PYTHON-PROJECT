nombres = ["ana", "luis", "mario", "sofia", "carlos"]

print("MENÚ DE OPCIONES")
print("1. Agregar nombre")
print("2. Mostrar nombres")
print("3. Cambiar un nombre")
print("4. Eliminar un nombre por posición")

opcion_valida = False

while not opcion_valida:
    opcion = input("Ingrese una opción (1-4): ")

    if opcion.isdigit():  
        opcion = int(opcion)
        if 1 <= opcion <= 4:
            opcion_valida = True
        else:
            print("La opción debe estar entre 1 y 4.")
    else:
        print("Debe ingresar un número.")

if opcion == 1:
    nombre_valido = False

    while not nombre_valido:
        nuevo = input("Ingrese el nombre a agregar: ").lower()

        if not nuevo.isalpha():
            print("El nombre solo debe contener letras.")
            continue

        if nuevo in nombres:
            print("Ese nombre ya existe, ingrese otro.")
            continue

        nombre_valido = True

    nombres.append(nuevo)
    print("Nombre agregado correctamente.")
    print("Lista actual:", nombres)

elif opcion == 2:
    print("Lista de nombres:")
    for i, nombre in enumerate(nombres):
        print(f"{i}: {nombre}")


elif opcion == 3:

    pos_valida = False

    while not pos_valida:
        pos = input(f"Ingrese la posición del nombre a cambiar (0-{len(nombres)-1}): ")

        if pos.isdigit():
            pos = int(pos)
            if 0 <= pos < len(nombres):
                pos_valida = True
            else:
                print("Posición fuera de rango.")
        else:
            print("Debe ingresar un número.")

    nuevo_valido = False
    while not nuevo_valido:
        nuevo_nombre = input("Ingrese el nuevo nombre: ").lower()

        if not nuevo_nombre.isalpha():
            print("El nombre solo debe contener letras.")
            continue

        if nuevo_nombre in nombres:
            print("Ese nombre ya existe, ingrese otro.")
            continue

        nuevo_valido = True

    nombres[pos] = nuevo_nombre
    print("Nombre cambiado correctamente.")
    print("Lista actual:", nombres)


elif opcion == 4:
    pos_valida = False

    while not pos_valida:
        pos = input(f"Ingrese la posición a eliminar (0-{len(nombres)-1}): ")

        if pos.isdigit():
            pos = int(pos)
            if 0 <= pos < len(nombres):
                pos_valida = True
            else:
                print("Posición fuera de rango.")
        else:
            print("Debe ingresar un número.")

    eliminado = nombres.pop(pos)
    print(f"Se eliminó: {eliminado}")
    print("Lista actual:", nombres)