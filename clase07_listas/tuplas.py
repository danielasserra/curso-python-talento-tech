# # TUPLAS

# # Son similares a las listas
# # Inmutables: no se pueden modificar
# # Se definen  entre paréntesis

# # Listas y Tuplas son casi iguales. Las listas son modificables y las tuplas no

# tupla = ("Maria", "Lucas", "Sol")
#     #       0        1       2

# # tupla[1] = "Pedro" --- TypeError: 'tuple' object does not support item assignment
# #                    --- No se puede modificar

# print(tupla)

# posicion = tupla.index("Sol") # indica en qué posicion se encuentra
# print(posicion)

# print(tupla.count("Lucas"))

# for t in tupla: # FOR para recorrer la tupla
#     print(t)


#------------------------------------------------
# TUPLE: convierte Listas a Tuplas
productos =[]
producto = input("Ingrese su producto / si desea terminar poner (fin): ").capitalize()

while (producto != "Fin"):
    productos.append(producto)
    producto = input("Ingrese su producto / si desea terminar poner (fin): ").capitalize()

print(productos)

productos = tuple(productos)

print(productos)

# LIST: convierte de tupla a lista

productos = list(productos)

print(productos)