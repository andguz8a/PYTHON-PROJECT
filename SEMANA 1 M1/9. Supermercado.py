precio = 2000
bandcantidad = True


while bandcantidad:
    cantidad = input("Ingrese cuántas unidades desea comprar: ")

    try:
        cantidad = int(cantidad)
        if cantidad <= 0:
            print("Ingrese un número mayor a 0.")
            continue
        bandcantidad = False
    except ValueError:
        print("Debe ingresar un número entero válido.")

subtotal = cantidad * precio

if cantidad >= 30:
    descuento = 0.15
elif cantidad >= 10:
    descuento = 0.05
else:
    descuento = 0

total_desc = subtotal - (subtotal * descuento)

if total_desc < 50000:
    total_final = total_desc + 5000
else:
    total_final = total_desc

print(f"Total final a pagar: ${total_final}")