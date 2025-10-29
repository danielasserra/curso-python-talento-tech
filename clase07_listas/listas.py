# # LISTAS
# Flexibilidad: permiten modificar, agregar y eliminar elementos
# Mutabilidad: utiles para resolver problemas
# Acceso por indices: permite acceder a elementos especificos

# usuarios = ["Maria", "Pedro", "Juan"] #cadenas
# datos_alumno = ["Juan", 23, "Rivadavia 2032", 2.3] #mixtas
# alumnos = [] #vacias

# APPEND: agrega elementos

#print(alumnos)

#alumnos.append("Sol")

#print(alumnos)

# #-------------------------------------
# # Agregar datos a la lista de alumnos hasta que el usuario pone fin.

# productos =[]
# producto = input("Ingrese su producto / si desea terminar poner (fin): ").capitalize()

# while (producto != "Fin"):
#     productos.append(producto)
#     producto = input("Ingrese su producto / si desea terminar poner (fin): ").capitalize()

# print(productos)

# print("------- Ver lista de productos --------")
# for producto in productos:
#     print(producto)
          
#-------------------------------------
# REMOVE -- ELIMINA ELEMENTO

# frutas = ["Manzana", "Banana", "Cereza", "Mandarina"]

# print(frutas)

# frutas.remove("Cereza")

# print(frutas)

#---------------------------------------
# BUSCAR Y ELIMINAR PRODUCTO

# productos = ["lavarropas", "celular", "desodorante", "computadora", "auriculares"]

# producto_busqueda = input("ingrese el producto que desea eliminar: ").lower()

# if (producto_busqueda in productos): # validar si el producto se encuentra en la lista
    
#     for producto in productos:
#         if (producto_busqueda == producto):
#             productos.remove(producto_busqueda)
#             print(f"producto {producto} fue eliminado de su lista ")
#             break
# else:
#     print("no se encontro")


#---------------------------------------
# CLEAR: elimina toda la lista de productos

# productos = ["lavarropas", "celular", "desodorante", "computadora", "auriculares"]
# print(productos)
# productos.clear() 
# print(productos)

#---------------------------------------
# POP: elimina y devuelve el ultimo elemento (o el que se marque segun indice)
# retiene momentaneamente el ultimo elemento y lo puede mostrar

#productos = ["lavarropas", "celular", "desodorante", "computadora", "auriculares"]

# print(productos)

# eliminado = productos.pop()

# print(productos)
# print(eliminado)

#productos.pop(3)
#print(productos)


#---------------------------------------
# INSERT: agrega un elemento en una posicion especifica

# productos = ["lavarropas", "celular", "desodorante", "computadora", "auriculares"]

# productos.insert(1, "secadora") # insert(posicion, elemento)

# print(productos)

#---------------------------------------
# INDEX: conocer en que posicion esta el elemento
nombres = ["Juan", "Marcos", "Josefina", "Maria", "Juan", "Sol"]

posicion = nombres.index("Marcos")
#print(posicion)

# si hay dos, toma el primero que encuentra
# si no existe en la lista, tira error

#---------------------------------------
# COUNT: cuenta la cantidad de veces que aparece un elemento
 
for nombre in nombres:
    nombre = (nombre.strip()).capitalize()
 
repetidos = nombres.count("Juan")
#print(f"Juan se repite {repetidos} veces")

#---------------------------------------
# REVERSE: invierte el orden de los elementos

nombres.reverse()
#print(nombres)

#---------------------------------------
# SORT: ordena alfabeticamente o de menor a mayor
nombres.sort()
#print(nombres)

#---------------------------------------
# EXTEND: unir dos listas

ListaA = ["Valentina", "Marcela", "Maria"]
ListaB = ["Azul", "Verde", "Rojo"]

print(ListaA)
print(ListaB)

ListaA.extend(ListaB)

print(ListaA)
print(ListaB) 