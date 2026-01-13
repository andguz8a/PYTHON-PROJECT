bandtecnica = True
bandlogica = True

while bandtecnica:

    tecnica = input("Ingrese nota prueba tecnica: ")

    try:
        tecnica = float(tecnica)
        if tecnica < 0 or tecnica > 5:
            print("La nota debe estar entre 0 y 5.")
            continue
        break
    except ValueError:
        print("Ingrese un valor valido")


while bandlogica:
    
    logica = input("Ingrese nota prueba logica: ")

    try:
        logica = float(logica)
        if logica < 0 or logica > 5:
            print("La nota debe estar entre 0 y 5.")
            continue
        break
    except ValueError:
        print("Ingrese un valor valido")



nota_final = (tecnica*0.7) + (logica*0.3)

if nota_final <= 5 and nota_final >= 3:
    print("Aprobado")
elif nota_final >= 2 and nota_final < 3:
    print("revision")
else:
    print("Reprobado")







