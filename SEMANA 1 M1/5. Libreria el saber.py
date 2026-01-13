libro = 25000
desestudiante = libro * 0.85
buclibreria = True

while buclibreria:

    print("s para si - n para no")
    estudiante = input("Es estudiante? (s/n): ").lower()

    if estudiante == "s":

        buccupon = True  # la bandera debe reiniciarse dentro del ciclo principal

        while buccupon:
            print("s para si - n para no")
            cupon = input("Tiene cupon? (s/n): ").lower()

            if cupon == "s":
                ingcupon = input("Ingrese su cupon: ").upper()

                if ingcupon == "LIBRO10":
                    descupon = desestudiante * 0.90
                    print(f"Total a pagar (estudiante + cupon) ${descupon} pesos")  # 10% adicional
                    buccupon = False

                else:
                    descupon = libro * 0.85
                    print(f"Total a pagar (estudiante): ${descupon} pesos")
                    buccupon = False

            elif cupon == "n":
                descupon = libro * 0.85
                print(f"Total a pagar (estudiante): ${descupon} pesos")
                buccupon = False

            else:
                print("Ingrese un valor valido")
                continue

    elif estudiante == "n":
        buccupon = True  

        while buccupon:
            print("s para si - n para no")
            cupon = input("Tiene cupon? (s/n): ").lower()

            if cupon == "s":
                ingcupon = input("Ingrese su cupon: ").upper()

                if ingcupon == "LIBRO10":
                    descupon = libro * 0.90
                    print(f"Total a pagar (cupon) ${descupon} pesos") 
                    buccupon = False
                else:
                    print(f"Total a pagar: ${libro} ")
                    buccupon = False
            else:
                print(f"Total a pagar: ${libro} ")
                buccupon = False
    else:
        print("Ingrese un valor válido")
        continue
            

    