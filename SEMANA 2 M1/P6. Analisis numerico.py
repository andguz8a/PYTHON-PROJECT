todos_positivos = False
al_menos_un_negativo = False
exactamente_un_cero = False


print("Ingrese tres números enteros:")

a = int(input("Número 1: "))
b = int(input("Número 2: "))
c = int(input("Número 3: "))


if a > 0 and b > 0 and c > 0:
    todos_positivos = True


if a < 0 or b < 0 or c < 0:
    al_menos_un_negativo = True


contador_ceros = 0

if a == 0:
    contador_ceros += 1
if b == 0:
    contador_ceros += 1
if c == 0:
    contador_ceros += 1

if contador_ceros == 1:
    exactamente_un_cero = True


print("\nRESULTADOS:")

if todos_positivos:
    print("Los tres números son positivos.")
else:
    print("No todos son positivos.")

if al_menos_un_negativo:
    print("Hay al menos un número negativo.")
else:
    print("No hay números negativos.")

if exactamente_un_cero:
    print("Hay un cero.")
else:
    print("No hay un cero.")