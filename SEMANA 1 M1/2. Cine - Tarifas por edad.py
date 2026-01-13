print("Tarifas de Cine por Edad")
tabla = f"{'Edad':<15}{'Precio'}\n"
tabla += f"{'< 5 años':<15}{'Gratis'}\n"
tabla += f"{'5 - 11 años':<15}{'$5.000'}\n"
tabla += f"{'12 - 59 años':<15}{'$8.000'}\n"
tabla += f"{'>= 60 años':<15}{'$4.000 (descuento adulto mayor)'}\n"

print(tabla)

while True:
    edad = int(input("Ingrese su edad: "))
    if edad < 0:
     print("Edad inválida. Por favor ingrese una edad válida.")
     continue
    elif edad < 5:
     precio = "Gratis"
     print(f"El precio de su entrada es: {precio}")
     continue
    elif 5 <= edad <= 11:
     precio = "$5.000"
     print(f"El precio de su entrada es: {precio}")
     continue
    elif 12 <= edad <= 59:
     precio = "$8.000"
     print(f"El precio de su entrada es: {precio}")
     continue
    else:
     precio = "$4.000 (descuento adulto mayor)"
     print(f"El precio de su entrada es: {precio}")
     continue




