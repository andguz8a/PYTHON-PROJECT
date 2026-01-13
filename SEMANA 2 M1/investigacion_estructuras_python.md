# 1. Listas
Qué son

Una lista es una colección ordenada de elementos que sí pueden cambiar después de crearse.
Ejemplo:

mi_lista = [10, "hola", 3.5]

Por qué son mutables

Son mutables porque puedes:

cambiar un elemento,

agregar nuevos,

eliminar otros,

reorganizarlos…

Python permite modificar directamente su contenido en memoria.

Situaciones donde resultan útiles

Guardar datos que pueden cambiar (productos, nombres, tareas).

Recorrer elementos uno por uno.

Almacenar colecciones dinámicas.

Ejemplo (crear, leer, modificar y eliminar)
# Crear
frutas = ["manzana", "pera", "uva"]

# Leer
print(frutas[1])     # "pera"

# Modificar
frutas[0] = "mango"

# Agregar
frutas.append("banano")

# Eliminar
frutas.remove("uva")   # elimina por valor
del frutas[1]          # elimina por índice

# 2. Tuplas
Qué son

Una tupla es como una lista, pero NO se puede modificar después de crearla.

mi_tupla = (10, 20, 30)

Por qué son inmutables

Python las crea en un espacio de memoria fijo, sin permitir cambios:

no puedes agregar elementos,

no puedes eliminar,

ni modificar.

Situaciones donde resultan útiles

Datos que no deben cambiar (coordenadas, fechas, colores fijos).

Mejor rendimiento (son más rápidas que las listas).

Usarlas como claves en diccionarios.

Ejemplo de acceso y recorrido
numeros = (5, 10, 15, 20)

# Acceso
print(numeros[2])  # 15

# Recorrido
for n in numeros:
    print(n)

# 3. Diccionarios
Qué son

Un diccionario almacena datos en pares clave : valor.
Es como una “tabla” donde buscas por la clave, no por la posición.

persona = {"nombre": "Ana", "edad": 25}

Cómo almacenan la información

Python usa una estructura interna llamada hash table, que permite búsquedas muy rápidas usando la clave.

Diferencias clave frente a listas y tuplas
Estructura	Cambia tamaño	Acceso	    Tipo de índice
Lista	         Sí	        rápido	    numérico
Tupla	         No	        rápido	    numérico
Diccionario	     Sí	        muy rápido	palabras (claves)

Ejemplo (agregar, consultar, modificar, eliminar)
cliente = {"nombre": "Carlos", "saldo": 500}

# Consultar
print(cliente["nombre"])

# Agregar
cliente["ciudad"] = "Bogotá"

# Modificar
cliente["saldo"] = 750

# Eliminar
del cliente["ciudad"]

# 4. Match-case
Qué es

Es una estructura de selección múltiple que permite comparar valores de manera más clara.
Similar a switch en otros lenguajes.

Desde qué versión existe

Existe desde Python 3.10.

Para qué se usa

Para manejar muchos casos sin usar tantos elif.

Para comparar valores de forma más organizada.

Para patrones más complejos (estructuras, tipos, rangos).

Diferencias frente a if / elif

if / elif evalúa condiciones.

match-case evalúa un solo valor contra varios posibles casos.

Es más limpio cuando hay muchas opciones.

Situaciones donde usarlo es más claro

Menús.

Tipos de usuario.

Estados de un sistema.

Respuestas fijas.

Ejemplo sencillo
opcion = input("Seleccione opción (a/b/c): ")

match opcion:
    case "a":
        print("Elegiste la opción A")
    case "b":
        print("Elegiste la opción B")
    case "c":
        print("Elegiste la opción C")
    case _:
        print("Opción no válida")
