tarifa = 2000
multa = 5000
buchoras = True

while buchoras:

    horas = input("Ingrese cuántas horas estuvo el vehículo: ")


    if horas.isdigit():   
        horas = int(horas)
    

        if horas < 0:
            print("Ingrese un valor valido.")
            continue
    
        else:
            if horas <= 5:
                total = horas * tarifa
            else:
                total = (horas * tarifa) + multa
                
            print(f"Total a pagar: ${total}")
            
    else:
        print("Ingrese un número válido.")
        continue
        


