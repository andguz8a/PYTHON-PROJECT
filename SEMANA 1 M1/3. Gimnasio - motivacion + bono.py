print("Gimnasio “Solo Leveling Fit”")
print("Motivacion + Bono")
print("≥ 4 días → '¡Excelente disciplina!' + gana 1 punto de energía")
print("2 o 3 → 'Bien, pero puedes dar más'")
print("0 o 1 → 'No aflojes, tú puedes mejorar'")
puntos = 0
while True:
    dias = int(input("Cuantos dias entrenaste esta semana?: "))
    if dias < 0:
     print("Ingrese solo numeros positivos")
     continue
    elif dias >=0 and dias <=1:
     print("No aflojes, tú puedes mejorar")
     continue
    elif dias >=2 and dias <=3:
     print("Bien, pero puedes dar más")
     continue
    elif dias >= 4 and dias <=7:
     puntos += 1
     print(f"¡Excelente disciplina!' + ganaste {puntos} punto de energía")
     continue
    else:
     print("Sobrepasaste los dias de la semana, valor invalido")
     continue
    

