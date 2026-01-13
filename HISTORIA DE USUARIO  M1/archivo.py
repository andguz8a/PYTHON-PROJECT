import csv
def guardar_csv(inventario, ruta, incluir_header=True):

    if not inventario:
        print("El inventario está vacío, no se puede guardar.")
        return False

    try:
        with open(ruta, mode="w", newline="", encoding="utf-8") as archivo:
            campos = ["nombre", "precio", "cantidad"]
            writer = csv.DictWriter(archivo, fieldnames=campos)

            if incluir_header:
                writer.writeheader()

            for producto in inventario:
                writer.writerow(producto)

        print(f"Inventario guardado en: {ruta}")
        return True

    except PermissionError:
        print(f"No tienes permisos para escribir en la ruta: {ruta}")
        return False
    except Exception as e:
        print(f"Error al guardar el archivo: {e}")
        return False
    
def cargar_csv(ruta):
    """
    Carga un archivo CSV y retorna una lista de productos válidos.

    Args:
        ruta (str): Ruta del archivo CSV a cargar.

    Returns:
        tuple: (lista_productos, filas_invalidas, mensaje_error)
            - lista_productos (list): Lista de diccionarios con productos válidos.
            - filas_invalidas (int): Número de filas inválidas omitidas.
            - mensaje_error (str|None): Mensaje de error si ocurre.
    """
    lista_productos = []
    filas_invalidas = 0
    mensaje_error = None

    try:
        with open(ruta, mode="r", encoding="utf-8") as archivo:
            reader = csv.DictReader(archivo)
            
            # Validar encabezado
            encabezado_esperado = ["nombre", "precio", "cantidad"]
            if reader.fieldnames != encabezado_esperado:
                mensaje_error = f"Encabezado inválido. Se esperaba: {encabezado_esperado}"
                return ([], 0, mensaje_error)

            for fila in reader:
                try:
                    # Validar que tenga 3 columnas
                    if len(fila) != 3:
                        filas_invalidas += 1
                        continue

                    nombre = fila["nombre"].strip()
                    precio = float(fila["precio"])
                    cantidad = int(fila["cantidad"])

                    if precio < 0 or cantidad < 0 or len(nombre) == 0 or len(nombre) > 20:
                        filas_invalidas += 1
                        continue

                    producto = {
                        "nombre": nombre.lower(),
                        "precio": precio,
                        "cantidad": cantidad
                    }
                    lista_productos.append(producto)

                except (ValueError, KeyError):
                    filas_invalidas += 1
                    continue

    except FileNotFoundError:
        mensaje_error = f"Archivo no encontrado: {ruta}"
    except UnicodeDecodeError:
        mensaje_error = f"Error de codificación al leer el archivo: {ruta}"
    except Exception as e:
        mensaje_error = f"Error al cargar el archivo: {e}"

    return (lista_productos, filas_invalidas, mensaje_error)