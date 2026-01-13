#Pide un nombre de usuario y un código numérico. Permite el ingreso solo si el usuario 
#no está en la lista restringida y su código cumple al menos una de las siguientes condiciones:
#Es múltiplo de 2.
#Termina en 7.

lista_restringida = ["anderson", "antoni", "defan", "junior"]
listra_ingresos = ["andres", "andrea", "daniel", "denilson", "fabian"]

usuario = ""
contraseña = ""
valido_usuario = False  # variable de control

while not valido_usuario:
    usuario = input("Ingrese su usuario: \n").lower()

    if not usuario.isalpha():
        print("Usuario inválido, solo debe tener letras")
        continue

    if usuario in lista_restringida:
        print("Usuario restringido. Inténtelo de nuevo")
        continue
    elif usuario in listra_ingresos:
        break
    else:
        print("usuario no registrado")
        continue

valido_usuario = True
    
valida = False
while not valida:
    contraseña = input("Ingrese su contraseña: \n")

    if not contraseña.isdigit():
        print("Debe ingresar solo números")
        continue  # vuelve a pedir la contraseña

    num = int(contraseña)

    # Condición: múltiplo de 2 O termina en 7
    if num % 2 == 0 or contraseña.endswith("7"):
        print("Ingreso valido")
        valida = True
    else:
        print("La contraseña debe ser múltiplo de 2 o terminar en 7")
    
    

   