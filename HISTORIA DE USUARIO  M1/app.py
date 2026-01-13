
from servicio import (
agregar_producto,
mostrar_inventario,
buscar_producto,
actualizar_producto,
eliminar_producto,
calcular_estadisticas     
)
from archivo import (
    guardar_csv,
    cargar_csv
)
def mostrar_menu():
    print("\n-------- MENU --------")
    print("1. Agregar producto") 
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Estadistica")
    print("7. Gurdar CSV")
    print("8. Cargar CSV")
    print("9. Salir \n")

def main():

    inventario = []

    menu = True

    while menu:
        
        mostrar_menu()
        opcion = input("Ingrese una opción válida del menú: ").strip()

        if opcion == "1": #Agregar producto

            retrmenu = True
            while retrmenu:

                agregarprod = True
                agregarcost = True
                agregarcant = True
                

                
                while agregarprod:
                    nombre = input("Ingrese el nombre del producto: ").strip()
                
                    if len(nombre) > 20:
                        print("Ingresa un valor valido")
                        continue
                    elif len(nombre) == 0:
                        print("Ingresa un valor valido")
                        continue
                    agregarprod = False


                
                while agregarcost:
                    try:
                        precio = float(input("Ingrese el costo del producto: "))
                        if precio <= 0:
                            print("Ingresa un valor valido")
                            continue
                        agregarcost = False
                    except ValueError:
                        print("Ingresa un valor valido")
                        continue


                
                while agregarcant:    
                    try:
                        cantidad = int(input("Ingrese la cantidad del producto: "))
                        if cantidad <= 0:
                            print("Ingresa un valor valido")
                            continue
                        agregarcant = False
                    except ValueError:
                        print("Ingresa un valor valido")
                        continue


                
                exito = agregar_producto(inventario, nombre, precio, cantidad)
                if not exito:
                    continue


                
                retagreprod = True
                while retagreprod:
                    repetir = input("¿Desea agregar otro producto? (s/n): ").lower()

                    if repetir == "s":
                        retagreprod = False
                        continue  

                    elif repetir == "n":
                        retagreprod = False
                        retrmenu = False
                        break  

                    else:
                        print("Ingrese 's' para sí o 'n' para no")
                        continue

        elif opcion == "2": # Mostrar inventario

            mostrar_inventario(inventario)
            continue

        elif opcion == "3": # Buscar producto

            nombre_buscar = input("Ingrese el nombre del producto a buscar: ").strip()

            if len(nombre_buscar) == 0:
                print("Ingrese un nombre válido.")
                continue

            producto = buscar_producto(
                inventario,
                nombre_buscar.lower()
            )

            if producto is None:
                print("Producto no encontrado en inventario.")
            else:
                print("\nPRODUCTO ENCONTRADO:")
                print(f"\nNombre:{producto['nombre']} | Precio:{producto['precio']} | Cantidad:{producto['cantidad']}  ")
        
        elif opcion == "4": #Actualizar producto

            actualizar_loop = True

            while actualizar_loop:

                buscar_nombre = input("Ingrese el nombre del producto a actualizar: ").strip()

                if len(buscar_nombre) == 0:
                    print("Ingrese un nombre válido.")
                    continue

                producto = buscar_producto(inventario, buscar_nombre.lower())

                if producto is None:
                    print("Producto no encontrado.")
                    seguir = input("¿Desea intentar nuevamente? (s/n): ").lower()
                    if seguir == "s":
                        continue
                    elif seguir == "n":
                        break
                    else:
                        print("Ingrese s para si o n para no")
                        continue

                print("\nProducto encontrado:")
                print(f"\nNombre:{producto['nombre']} | Precio:{producto['precio']} | Cantidad:{producto['cantidad']}  ")

                # Bandera para precio
                val_precio = True
                nuevo_precio = None

                while val_precio:
                    opcion_precio = input("¿Desea actualizar el precio? (s/n): ").lower()
                    if opcion_precio == "s":
                        try:
                            nuevo_precio = float(input("Ingrese el nuevo precio: "))
                            if nuevo_precio <= 0:
                                print("Precio inválido.")
                                continue
                            val_precio = False
                        except ValueError:
                            print("Ingrese un valor numérico válido.")
                            continue
                    elif opcion_precio == "n":
                        val_precio = False
                    else:
                        print("Ingrese s para si o n para no")

                val_cantidad = True
                nueva_cantidad = None

                while val_cantidad:
                    opcion_cantidad = input("¿Desea actualizar la cantidad? (s/n): ").lower()
                    if opcion_cantidad == "s":
                        try:
                            nueva_cantidad = int(input("Ingrese la nueva cantidad: "))
                            if nueva_cantidad <= 0:
                                print("Cantidad inválida.")
                                continue
                            val_cantidad = False
                        except ValueError:
                            print("Ingrese un número válido.")
                            continue
                    elif opcion_cantidad == "n":
                        val_cantidad = False
                    else:
                        print("Ingrese s para si o n para no")
                        continue

                actualizar_producto(
                    inventario,
                    buscar_nombre,
                    nuevo_precio=nuevo_precio,
                    nueva_cantidad=nueva_cantidad
                )

                repetir = input("\n¿Desea actualizar otro producto? (s/n): ").lower()
                if repetir == "s":
                    continue
                elif repetir == "n":
                    actualizar_loop = False   
                else:
                    print("Ingrese s para si o n para no, vuelva a intentarlo")
                    continue

        elif opcion == "5": #Eliminar producto

            eliminar_loop = True

            while eliminar_loop:

                nombre_eliminar = input("Ingrese el nombre del producto a eliminar: ").strip()

                if len(nombre_eliminar) == 0:
                    print("Ingrese un nombre válido.")
                    continue

                producto = buscar_producto(inventario, nombre_eliminar.lower())

                if producto is None:
                    print("Producto no encontrado.")
                    retry = input("¿Desea intentar nuevamente? (s/n): ").lower()
                    if retry == "s":
                        continue
                    elif retry ==  "n":
                        break
                    else:
                        print("Ingrese s para si o n para no, vuelva a intentarlo")
                        continue

                print("\nProducto encontrado:")
                print(f"\nNombre:{producto['nombre']} | Precio:{producto['precio']} | Cantidad:{producto['cantidad']}  \n")

                confirmar = input("¿Confirma eliminar este producto? (s/n): ").lower()

                if confirmar == "s":
                    eliminado = eliminar_producto(inventario, nombre_eliminar)

                    if not eliminado:
                        continue
                elif confirmar == "n":
                    print("Eliminación cancelada.")
                else:
                    print("Ingrese s para si o n para no")
                    continue

                repetir = input("\n¿Desea eliminar otro producto? (s/n): ").lower()
                if repetir == "s":
                    continue
                elif repetir == "n":
                    eliminar_loop = False
                    break
                else:
                    print("Ingrese s para si o n para no, vuelva a intentarlo")
                    continue
                    
        elif opcion == "6": #Estadistica del inventario
            
                print("\n ESTADÍSTICAS DEL INVENTARIO\n")

                estadisticas = calcular_estadisticas(inventario)

                if estadisticas is None:
                    print("El inventario está vacío. No hay estadísticas para mostrar.")
                    
                else:
                    print(f"Unidades totales: {estadisticas['unidades_totales']}")
                    print(f"Valor total del inventario: {estadisticas['valor_total']:.2f}")
                    print(f"Producto más caro: {estadisticas['producto_mas_caro'][0]} (${estadisticas['producto_mas_caro'][1]})")
                    print(f"Producto con mayor stock: {estadisticas['producto_mayor_stock'][0]} ({estadisticas['producto_mayor_stock'][1]} unidades)")

        elif opcion == "7": #Guardar csv
            if not inventario:
                print("No hay productos para guardar.")
                continue

            ruta = input("Ingrese el nombre del archivo CSV a guardar: ").strip()
            if len(ruta) == 0:
                print("Nombre de archivo inválido.")
                continue

            if not ruta.endswith(".csv"):
                ruta += ".csv"

            guardar_csv(inventario, ruta)

        elif opcion == "8": #cargar csv ( sobrescribe o fusiona )
            ruta = input("Ingrese el nombre del archivo CSV a cargar: ").strip()
            if len(ruta) == 0:
                print("Nombre de archivo inválido.")
                continue
            if not ruta.endswith(".csv"):
                ruta += ".csv"

            productos_cargados, filas_invalidas, error = cargar_csv(ruta)

            if error:
                print(f" {error}")
                continue

            if not productos_cargados:
                print("No se cargaron productos válidos desde el archivo.")
                continue

            # Preguntar política de fusión/reemplazo
            opcion_sobrescribir = input("¿Sobrescribir inventario actual? (S/N): ").lower()

            if opcion_sobrescribir == "s":
                inventario = productos_cargados
                accion = "Reemplazo total"
            else:
                # Fusión: sumar cantidades si ya existe, actualizar precio si difiere
                for p in productos_cargados:
                    existente = next((prod for prod in inventario if prod["nombre"] == p["nombre"]), None)
                    if existente:
                        existente["cantidad"] += p["cantidad"]
                        if existente["precio"] != p["precio"]:
                            existente["precio"] = p["precio"]
                    else:
                        inventario.append(p)
                accion = "Fusión de inventario"

            print(f"\nProductos cargados: {len(productos_cargados)}")
            if filas_invalidas > 0:
                print(f"Filas inválidas omitidas: {filas_invalidas}")
            print(f"Acción realizada: {accion}")    

        elif opcion == "9":
            print("Saliendo del menu....")
            menu = False

        else:
            print("Opcion invalida!")
            continue
    

main()
         

#mejoras futura:
#agregar opciones para devolver al menu si ingresas a una opcion

#no me alcanzo el tiempo para lo demas, mala mia antony



