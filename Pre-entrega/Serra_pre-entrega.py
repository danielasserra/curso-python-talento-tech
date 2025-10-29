# PRE ENTREGA
# PYTHON
# TALENTO TECH
# DANIELA SERRA

# Lista de productos
lista_productos = [["Tomate", "Verduleria", 3500]] # nombre, categoria, precio

# MENU
menu = "\n================================\n===== Gestion de Productos =====\n================================\n\n 1.  Agregar Producto \n 2.  Mostrar Producto \n 3.  Buscar Producto \n 4.  Eliminar Producto \n 5.  Salir \n\n================================"

print(menu)

opcion = int(input("\nSeleccione el numero de gestion a realizar: "))
while (opcion < 1 or opcion > 5):
    print("\nNumero inválido.\nDebe ingresar una opción entre 1 y 5. \nInténtelo nuevamente.")
    opcion = int(input("\nSeleccione el numero de gestion a realizar: "))

while (opcion != 5):

    if (opcion == 1): # Agregar Producto

        sublista_productos = []

        nombre = input("\nIngrese el nombre del producto a agregar: ").capitalize().strip()
        categoria = input("\nIngrese la categoria del producto a agregar: ").capitalize().strip()
        precio = int(input("\nIngrese el precio del producto a agregar: "))

        sublista_productos.append(nombre)
        sublista_productos.append(categoria)
        sublista_productos.append(precio)

        lista_productos.append(sublista_productos)

        print("\n---------------------------------")
        print(f"\nProducto {sublista_productos} agregado con exito")
        print(f"\nLista actual: {lista_productos}")

    elif (opcion == 2): # Mostrar productos

        for posicion in range(len(lista_productos)):

            print(f"\nProducto {posicion + 1} : {lista_productos[posicion]}")


    elif (opcion == 3): # Buscar
        
        busqueda_producto = input("\nIngrese el producto que desea buscar: ").capitalize().strip()
        encontrado = False

        for producto in lista_productos:

            if (busqueda_producto == producto[0]):

                print("\n---------------------------------")
                print(f"\nEl producto {busqueda_producto} se encuentra en la lista de productos")
                print(f"Categoría: {producto[1]} | Precio: ${producto[2]}")

                encontrado = True

                break

        if (not encontrado):

            print("\n---------------------------------")
            print(f"\nEl producto {busqueda_producto} no se encuentra en la lista.")


    elif (opcion == 4): # Eliminar

        eliminar_producto = input("\nIngrese el producto que desea eliminar: ").capitalize().strip()
        encontrado = False

        for producto in lista_productos:

            if (producto[0] == eliminar_producto):
                lista_productos.remove(producto)

                print("\n---------------------------------")
                print(f"\nEl producto {eliminar_producto} fue eliminado con éxito de la lista.")
                print(f"\nLista actual: {lista_productos}")

                encontrado = True

                break
                
        if (not encontrado):

            print("\n---------------------------------")
            print(f"\nEl producto {eliminar_producto} no se encuentró en la lista.")

#---------------------------

    print("\n---------------------------------")
    input("Presione Enter para volver al menú...")

    print(menu)
    
    opcion = int(input("\nSeleccione el numero de gestion a realizar: "))

    while (opcion < 1 or opcion > 5):
        print("\nNumero inválido.\nDebe ingresar una opción entre 1 y 5. \nInténtelo nuevamente.")
        opcion = int(input("\nSeleccione el numero de gestion a realizar: "))


if (opcion == 5):
    print("\n--------------------------------------------")
    print("- Gracias por utilizar nuestros servicios -")
    print("--------------------------------------------\n")