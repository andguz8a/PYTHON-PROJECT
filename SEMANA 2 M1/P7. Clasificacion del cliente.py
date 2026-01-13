valido_monto = False
valido_membresia = False


while not valido_monto:
    monto = input("Ingrese el monto total de la compra: ")

    if monto.replace(".", "", 1).isdigit(): 
        monto = float(monto)

        if monto < 0:
            print("Error: el monto no puede ser negativo.")
        else:
            valido_monto = True
    else:
        print("Error: debe ingresar un número válido.")


while not valido_membresia:
    membresia = input("Tipo de membresía (a = activa / t = temporal / n = ninguna): ").lower()

    if membresia in ("a", "t", "n"):
        valido_membresia = True
    else:
        print("Error: ingrese 'a', 't' o 'n'.")



monto_alto = monto >= 500
monto_medio = 200 <= monto < 500
activa = membresia == "a"
temporal = membresia == "t"

if monto_alto and activa:
    print("Cliente Premium")

elif monto_medio or temporal:
    print("Cliente Frecuente")

else:
    print("Cliente Regular")