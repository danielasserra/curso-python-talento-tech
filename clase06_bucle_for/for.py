# # FOR

# """Herramienta que recorre secuencias automáticamente
# #Ideal iterar sobre listas, cadenas, rangos numericos
# Simplifica tareas repetitivas con gestion manual de indices"""


# # LISTAS
# alumnos = ["Maria", "Pedro", "Juan", "Tomas"] # 4 elementos
# # indice  [   0        1       2        3   ]

# # recorrer cada elemnento con For
# # poner la variable que voy a recorrer en forma singular

# for alumno in alumnos:
#     print(alumno)


# # ------------------------------------------

# # CADENAS
# palabra = "Juan"
# # palabra = ["J", "u", "a", "n"]

# for letra in palabra:
#     print(letra)



# # ------------------------------------------

# # --------------------- #
# # BUSQUEDA DE PRODUCTOS #
# # --------------------- #

# # 1 - FOR CON BREAK
 
# productos = ["Lavarropas", "Batidora", "Cafetera", "Impresora", "Celular"]

# busqueda =  input("ingrese el producto a buscar: ").capitalize()

# encontrado = ""

# for producto in productos:
#     if (producto == busqueda):
#         encontrado = producto
#         break
#     print ("Buscando...")

# if (encontrado != ""):
#      print("producto encontrado: " + producto)
# else:
#     print("Producto inexistente")

# # ------------------------------------------

# # 2 - BREAK
 
# productos = ["Lavarropas", "Batidora", "Cafetera", "Impresora", "Celular"]

# busqueda =  input("ingrese el producto a buscar: ").capitalize()

# for producto in productos:
#     if (producto == busqueda):
#         print("producto encontrado: " + producto)
#         break
#     print ("Buscando...")
# else:
#         print("Producto inexistente")

# # ------------------------------------------

# CONTINUE

# Numeros Impares
for numero in range(1, 10):
    if (numero % 2 == 0):
        continue # no permite que continue el codigo, vuelve a empezar el bucle 
                 # evita los numeros pares

    print(numero )