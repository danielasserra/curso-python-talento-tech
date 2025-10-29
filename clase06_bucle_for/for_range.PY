# FOR DE LISTAS CON RANGE
# Vamos a utilizar un rango numerico para acceder a los valores de la lista

frutas = ["banana", "frutilla", "manzana", "pera", "anana"]
# Indice     0           1          2         3       4

print(len(frutas)) #5

for posicion in range(len(frutas)):
                #range (5)
    # print(posicion) # crea e imprime un rango numerico del 0 al 4, la cantidad de elementos de la lista
    # print(f"Producto {posicion} : {frutas[posicion]}")
                    #     0           banana (fruta en posicion 0)
                    #     1           frutilla (fruta en posicion 1)
                    #     2           manzana (fruta en posicion 2)
                     
    print(f"Producto {posicion + 1} : {frutas[posicion]}") # para que comience en uno y no en cero

 
