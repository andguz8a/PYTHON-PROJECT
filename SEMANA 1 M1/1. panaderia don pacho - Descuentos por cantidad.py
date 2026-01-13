print (" ** PROMOCION PANEDERIA DON PACHO ** ")
print(" 10% DE DESCUENTO POR COMPRAS SUPERIORES A 20 PANES ")
print(" 50% DE DESCUENTO POR COMPRAS SUPERIORES A 50 PANES ")

pan = 300

while True:

    cantidad = int(input("Ingrese la cantidad de panes que desea comprar: "))
    if cantidad <= 0:
     print("Cantidad no valida")
     continue
    elif cantidad <= 20:
     total = pan * cantidad
     print(f"El total a pagar es: {total} pesos")
     continue
    elif cantidad > 20 and cantidad <= 50:
     descuento = (pan * cantidad) * 0.10
     total = (pan * cantidad) - descuento
     print(f"El total a pagar con el 10% de descuento es: {total} pesos")
     continue
    elif cantidad > 50:
     descuento = (pan * cantidad) * 0.50
     total = (pan * cantidad) - descuento
     print(f"El total a pagar con el 50% de descuento es: {total} pesos")
     continue
