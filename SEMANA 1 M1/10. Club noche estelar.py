bandedad = True
banddoc = True


while bandedad:
    edad = input("Ingrese su edad: ")

    try:
        edad = int(edad)
        if edad <= 0:
            print("Ingrese una edad válida.")
            continue
        bandedad = False
    except ValueError:
        print("Debe ingresar un número válido.")



if edad < 18:
    print("Entrada denegada")

else:
    
    while banddoc:
        print("s para si / n para no")
        doc = input("¿Tiene documento? (s/n): ").lower()

        if doc == "s":
            print("Puede entrar.")
            banddoc = False

        elif doc == "n":
            print("Debe presentar documento.")
            bandDoc = False

        else:
            print("Ingrese una opción válida (s/n).")