positivas = 0
negativas = 0

edad_valida = True   # Controla el ciclo principal

while edad_valida:
    edad = input("Ingrese su edad (0 para salir): ")

    # Validar que sea un número entero positivo
    if not edad.isdigit():
        print("Error: Debe ingresar una edad válida (solo números).")
        continue

    edad = int(edad)

    # Condición de salida
    if edad == 0:
        edad_valida = False
        break

    # Pregunta de programación
    respuesta = input("¿Te gusta programar? (s/n): ").lower()

    # Validar entrada
    while respuesta not in ("s", "n"):
        print("Error: responda solo 's' o 'n'.")
        respuesta = input("¿Te gusta programar? (s/n): ").lower()

    # Contabilizar respuestas
    if respuesta == "s":
        positivas += 1
    else:
        negativas += 1

print("\nResultados finales:")
print("Respuestas afirmativas:", positivas)
print("Respuestas negativas:", negativas)