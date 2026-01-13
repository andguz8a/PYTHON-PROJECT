#Solicita la edad, si tiene licencia de conducir y si posee un vehículo propio.
#Determina si la persona puede participar en una competencia, aplicando las siguientes reglas:
#condicions:
#-edad minima: 18 años
#-debe tener licencia de conducir vigente
#-vehiculo propio o prestamo autorizado
#Evalua con combinaciones de and y or para determinar si la persona es apto o no apto

control = True
while control:
   
   valido = True
   while valido:
      edad = (input("Ingrese su edad: "))
      if not edad.isdigit():
         print("Debe ingresar solo numeros enteros positivos")
         continue
      edad = int(edad)
      if edad < 18:
        print("No puede participar, edad minima 18")
        continue
      valido = False

   valido2 = True 
   while valido2:
       print("s = si, n = no")
       licencia = input("¿Tiene licencia de conduccion? (s/n): ").lower()
       if licencia not in ('s', 'n'):
        print("ingrese s para si y n para no")
        continue
       valido2 = False

       
   valido3 = True 
   while valido3:
       print("s = si, n = no") 
       vehiculo = input("¿Tiene vehiculo propio (s/n): ").lower()
       if vehiculo not in ('s', 'n'):
        print("ingrese s para si y n para no")
        continue
       valido3 = False

   valido4 = True 
   while valido4:
       print("s = si, n = no") 
       prestamo = input("¿Tiene Vehiculo con prestamo autorizado? (s/n): ").lower()
       if prestamo not in ('s', 'n'):
        print("ingrese s para si y n para no")
        continue
       valido4 = False
   tiene_vehiculo = vehiculo == "s" or prestamo == "s"
   if edad >= 18 and licencia == "s" and tiene_vehiculo:
    print("Apto para competir")
   else:
    print ("No apto para competir")
     




