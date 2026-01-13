#INVENTARIO

opcion_menu = True

#creamos nuestra lista vacia
inventario = [] 

#definicimos la funcion agregrar_productos y haciendo uso de bucles y condicionales
#damos sentido a nuestra funcion para ser utilizada mas adelante.
def agregar_producto(): 
   #declaramos nuestras banderas
   agregarprod = True
   agregarcost = True
   agregarcant = True
   retrmenu = True
   #Realizamos nuestro bucle para manejo de errores y condicionales
   while agregarprod:
      ing_prod = str(input("Ingrese el nombre del producto: ")).lower()

      if len(ing_prod) > 20:
         print("El nombre del producto no puede tener mas de 20 caracteres")
         return
      
      existe = False  
      #for nos sirve para recorrer listas y diccionarios          
      for prod in inventario: 
         if prod["nombre"] == ing_prod:
            existe = True
            break
      if existe:
         print("Este producto ya se encuentra en inventario")
         continue
      agregarprod = False
   #Bucle para manejo de errores y condicionales de nuestra opcion agregar costo
   while agregarcost: 

      ing_cost = input("Ingrese el costo del producto: ")
      #Try except para manejo de errores en nuestra variable flotante
      try:
         ing_cost = float(ing_cost)
         if ing_cost <= 0:
            print("Ingrese un valor valido")
            continue
         agregarcost = False
      except ValueError:
         print("Ingrese un valor valido")
         continue
     
   #Bucle para nuestra opcion ingresar cantidad
   while agregarcant:

      ing_cant = input("Ingrese la cantidad del producto: ")
      #Try except para manejo de errores de nuesta variable de tipo entero
      try:
         ing_cant = int(ing_cant)
         if ing_cant <= 0:
            print("Ingrese un valor valido")
            continue
         agregarcant = False
      except ValueError:
         print("Ingrese un valor valido")
         continue
   #Creacion de nuestro diccionario            
   producto = {
      "nombre": ing_prod,
      "precio": ing_cost,
      "cantidad": ing_cant}
   #metodo para guardar nuestro diccionario en nuestra lista
   inventario.append(producto)
   print("Producto agregado correctamente")
   #Bucle para la opcion de agregar producto
   while retrmenu:
       retmenu = input("desea agregar otro producto? (s/n): ").lower()
       if retmenu == "s":
         return agregar_producto()
       if retmenu == "n":
         retrmenu = False
       else:
         print("Ingrese s para si o n para no")
         continue
#definimos funcion para mostrar_inventario, esta funcion nos sirve para
#que se imprima el inventario si hay productos registrados, de lo contrario
#imprimira el mensaje de que el inventario esta vacio
def mostrar_inventario():
   if len(inventario) == 0:
         print("El inventario esta vacio")
   else:
      print("\n------------- INVENTARIO ----------------")
      for nom in inventario:
         print(f"Producto:{nom['nombre']} | Precio:{nom['precio']} | Cantidad:{nom['cantidad']}  ")

#en esta funcin declarada, se encuentra el proceso de calculo de los productos
# en inventario (precio x cantidad)    
def calcular_estadisticas():
   #variable de almacenamiento para almacenar los valores de todos
   #los productos y se vayan sumando
   valor_total = 0 

   if len(inventario) == 0:
         print("El inventario esta vacio")
   else:
      #Bucle for para recorrer inventario y optener precios
      #y cantidades de cada producto para realizar la operacion matematica
      for pro in inventario:
         valor_total += pro["precio"] * pro["cantidad"]
      #aqui usamos la funcion len para ver cuantos productos hay en nuestra lista
      total_productos = len(inventario) 

      print("Cantidad de productos ingresados: ", total_productos)
      print("Valor total del inventario: ", valor_total)
   
#
while opcion_menu:
   #Nuestro menu principal de opciones
   print("\n-------- MENU --------")
   print("1. Agregar producto") #Opcion para llamar la funcion agregar_producto()
   print("2. Mostrar inventario")#Opcion para llamar la funcion mostrar_inventario()
   print("3. Calcular estadistica")#Opcion para llamar la funcion calcular_estadistica()
   print("4. Salir \n")

   opcion = input("Ingrese una opcion valida del menu: ")
   #condicionales para el llamado de las funciones definidas y el manejo de opciones
   #invalidas.
   if opcion == "1":
      agregar_producto()
      continue
   elif opcion == "2":
      mostrar_inventario()
      continue
   elif opcion == "3":
      calcular_estadisticas()
      continue
   elif opcion == "4":
      print("Operacion finalizada, saliendo del menu...")
      opcion_menu = False
   else:
      print("Opcion invalida")


      
"""
El objetivo de esta semana es afianzar nuestro conocimientos en condicionales 
tales como (if - elif -else), adicional a eso practicar con los nuevos recursos
dados en la semana como definir funsiones, la creacion y edicion de listas y
diccionarios, tambien hacer uso correcto de los bucles y banderas, con lo cual
este codigo demuestra el bueno manejo por nuestra parte de las herramientas 
de python.
"""

     
        



