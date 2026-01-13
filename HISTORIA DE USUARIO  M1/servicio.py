inventario = []
#Funcion para opcion 1
def agregar_producto(inventario, nombre, precio, cantidad):

   if len(nombre) > 20:
      print("El nombre del producto no puede tener mas de 20 caracteres")
      return False
   
   #for nos sirve para recorrer listas y diccionarios          
   for prod in inventario: 
      if prod["nombre"] == nombre:
         print("Este producto ya se encuentra en inventario")
         return False
      
   if precio <= 0:
      print("Ingrese un valor valido")
      return False
     
   if cantidad <= 0:
      print("Ingrese un valor valido")
      return False
   #Creacion de nuestro diccionario            
   producto = {
      "nombre": nombre,
      "precio": precio,
      "cantidad": cantidad}
   #metodo para guardar nuestro diccionario en nuestra lista
   inventario.append(producto)
   print("Producto agregado correctamente")
   return True 
   #declaramos nuestras banderas

   
#Funcion para opcion 2
def mostrar_inventario(inventario):
   if len(inventario) == 0:
         print("\nEl inventario esta vacio")
   else:
      print("\n------------- INVENTARIO ----------------")
      for nom in inventario:
         print(f"\nProducto:{nom['nombre']} | Precio:{nom['precio']} | Cantidad:{nom['cantidad']}  ")

#Funcion para opcion 3
def buscar_producto(inventario, nombre):
   for producto in inventario:
      if producto["nombre"] == nombre:
         return producto
   return None

def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    nombre = nombre.lower()   # Normalizar para comparar sin importar mayúsculas

    for producto in inventario:
        if producto["nombre"].lower() == nombre:

            if nuevo_precio is not None:
                producto["precio"] = nuevo_precio

            if nueva_cantidad is not None:
                producto["cantidad"] = nueva_cantidad

            print("Producto actualizado correctamente.")
            return True

    print("El producto no existe en el inventario.")
    return False

def eliminar_producto(inventario, nombre):

    nombre = nombre.lower()

    for i, producto in enumerate(inventario):
        if producto["nombre"].lower() == nombre:
            inventario.pop(i)
            print("Producto eliminado correctamente.")
            return True

    print("El producto no existe en el inventario.")
    return False

def calcular_estadisticas(inventario):
   
    if not inventario:
        return None  # Inventario vacío, no hay estadísticas

    # Cálculo de unidades totales
    unidades_totales = sum(producto["cantidad"] for producto in inventario)

    # Cálculo del valor total del inventario
    valor_total = sum(producto["precio"] * producto["cantidad"] for producto in inventario)

    # Producto más caro
    producto_mas_caro = max(inventario, key=lambda p: p["precio"])

    # Producto con mayor stock
    producto_mayor_stock = max(inventario, key=lambda p: p["cantidad"])

    # Retorno de todas las estadísticas
    return {
        "unidades_totales": unidades_totales,
        "valor_total": valor_total,
        "producto_mas_caro": (producto_mas_caro["nombre"], producto_mas_caro["precio"]),
        "producto_mayor_stock": (producto_mayor_stock["nombre"], producto_mayor_stock["cantidad"])
    }