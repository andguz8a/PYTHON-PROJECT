bucnombres = True
nombres = []

while bucnombres:
    
    nombre = input("Ingresa un nombre: ").upper().strip()
    
    if nombre == "":
        continue
    
    
    
    nombres.append(nombre)

    contnombres = {}
    for n in nombres:
        if n in contnombres:
            contnombres[n] += 1
        else:
            contnombres[n] = 1

    if nombre == "FIN":
        bucnombres = False
        print("Numero de nombres ingresados", len(nombres))
        for nombre, cantidad in contnombres.items():
            if cantidad > 1:
                print(f"El nombre {nombre} esta repetido {cantidad} veces.")