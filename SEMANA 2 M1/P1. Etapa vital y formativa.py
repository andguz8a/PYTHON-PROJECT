# Menor de 6 años -> Infante
# Entre 6 y 17 años y estudia -> Estudiante escolar
# Entre 18 y 25 años y estudia -> Universitario
# Mayor de 25 años y trabaja -> Adulto activo
# Mayor de 60 años y no trabaja -> Adulto mayor jubilado
# En cualquier otro caso -> No determinado
control = True

while control:
   
 valido = True
 valido2 = True
 valido3 = True

 while valido:
     edad = (input("Ingrese su edad: "))
     if not edad.isdigit():
         print("Debe ingresar solo numeros enteros positivos")
         continue
     edad = int(edad)
     if edad < 6:
        print("Infante")
        continue
     valido = False


 while valido2:
     print("s = si, n = no")
     estudia = input("¿Está estudiando actualmente? (s/n): ").lower()
     if estudia not in ('s', 'n'):
      print("ingrese s para si y n para no")
      continue
     valido2 = False   
    
 while valido3:
     print("s = si, n = no") 
     trabaja = input("¿Está trabajando actualmente? (s/n): ").lower()
     if trabaja not in ('s', 'n'):
      print("ingrese s para si y n para no")
      continue
     valido3 = False

 if edad >= 6 and edad <= 17 and estudia == "s" and trabaja == "n":
  print("Estudiante escolar")
 elif edad > 17 and edad < 26 and estudia == "s" and trabaja == "n":
  print("Universitario")
 elif edad > 25 and estudia == "n" and trabaja == "s":
   print("Adulto activo")
 elif edad > 60 and estudia == "n" and trabaja == "n":
   print("Adulto mayor jubilado")
 else:
   print("No determinado")
 