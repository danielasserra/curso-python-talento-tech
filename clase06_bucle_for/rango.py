# RANGE

# Funcion para secuencias numericas
# Controlar repeticiones en for
# Permite definir inicio paso y fin de la secuencia



# USOS:

# INDICA SOLO DONDE TERMINA
# Empieza en CERO, su rango es de uno en uno.

for x in range(5): # 0, 1, 2, 3, 4
    print(x)


# INDICAR DONDE INICIA Y DONDE 
# Su paso siempre es uno en uno

for x in range(4, 10): # 4, 5, 6, 7, 8, 9
    print(x)


# INDICAR DONDE INCIA, DONDE TERMINA Y PASO
for p in range (0, 10, 1): # 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 
    print(p)

for p in range (0, 10, 2): # 0, 2, 4, 6, 8 
    print(p)

for p in range (10, 0, -1): # -10, -9, -8, -7, -6, -5, -4, -3, -2, -1
    print (p)
