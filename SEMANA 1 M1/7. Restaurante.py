menu = 12000
iva = 0.08
bebida = 3000
bandopciones = True

while bandopciones:
    print("s para si / n para no")
    opcion = input("Desea incluir bebida? (s/n): ").lower()

    if opcion == "s":
        valor = menu + bebida
        bandopciones = False
        
    elif opcion == "n":
        valor = menu
        bandopciones = False
    else:
        print("Ingrese un valor valido")
        continue
    valor_iva = valor * iva

    valorfinal = valor + valor_iva

    print(f"El costo total de su pedido es: ${valorfinal:.0f} con iva incluido de {valor_iva:.0f}")
    

        


    





