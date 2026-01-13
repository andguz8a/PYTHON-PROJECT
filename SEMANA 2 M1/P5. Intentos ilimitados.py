"""
Simula un inicio de sesión con usuario y contraseña predefinidos. 
Permite hasta tres intentos. Si ambos campos están vacíos, el intento no cuenta.
 Finaliza al alcanzar el máximo o lograr acceso exitoso. 
 Evalúa cada combinación con operadores lógicos y muestra el motivo del fallo.
"""
usuario_correcto = "anderson"
clave_correcta = "1234"

intentos = 0
limite = 3

while intentos < limite:
    print(f"\nIntento {intentos + 1} de {limite}")
    
    usuario = input("Ingrese usuario: ").strip()
    clave = input("Ingrese contraseña: ").strip()

    # Si ambos están vacíos, no suma intento
    if usuario == "" and clave == "":
        print("Ambos campos están vacíos. Este intento NO se cuenta.")
        continue  # vuelve arriba sin sumar intento

    # Validación principal
    if usuario == usuario_correcto and clave == clave_correcta:
        print("¡Bienvenido!")
        break

    # Mostrar motivo del fallo
    if usuario != usuario_correcto and clave != clave_correcta:
        print("Usuario y contraseña incorrectos.")
    elif usuario != usuario_correcto:
        print("Usuario es incorrecto.")
    else:
        print("Contraseña es incorrecta.")

    intentos += 1  # este solo cuenta cuando no está vacío

if intentos == limite:
    print("\nHas alcanzado el máximo de intentos permitidos.")