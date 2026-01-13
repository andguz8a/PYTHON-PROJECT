print("Heladería “Frosty”")
print("Sabores y precios:")
print("Chocolate = 4000")
print("Vainilla = 3.500")
print("Topping opcional = 1000")
chocolate = 4000
vainilla = 3500
topping = 1000

while True:
    while True:
     sabor = input("Ingrese el sabor: ").lower()
     if sabor == "chocolate" or sabor == "vainilla":
        break
     else:
       print("Sabor no disponible")
       continue

    while True:
     print("s = si, n = no")
     top= input("desea agregarle un topping? (s/n): ").lower()
     if top == "s" or top == "n":
        break
     else:
      print("Respuesta incorrecta, intentelo otra vez")

    

    if sabor == "chocolate" and top == "s":
     costo = chocolate + topping
     print(f"El costo total es {costo}")
     continue
    elif sabor == "vainilla" and top == "s":
     costo = vainilla + topping
     print(f"El costo toaltal es {costo}")
     continue
    elif sabor == "chocolate" and top == "n":
     costo = chocolate
     print(f"El costo total es {costo}")
     continue
    elif sabor == "vainilla" and top == "n":
     costo = vainilla
     print(f"El costot total es {costo}")
     continue
