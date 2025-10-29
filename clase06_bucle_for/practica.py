# usuarios = ["maria", "",  "juan", "pedro", "", " ", "Albeto", "lucas", "sol"]

# for usuario in usuarios:

#     #normalizar (poner todos los valores de una unica forma ):
#     usuario = (usuario.strip()).capitalize()
#             #  strip: elimina espacios. Ej. " maria" = "maria"
#             #  capitalize: 1er letra mayuscula. Ej. "Maria"

#     if ("a" in usuario.lower() and usuario != ""):
#          print(usuario)

# #----------------------------------------------------

usuarios = ["juan", "Albeto", "pedro", "lucas", "sol"]

for posicion in range(len(usuarios)):
    print(posicion)
    print(usuarios[posicion])
    #print(f"Posicion {posicion} : {usuarios[posicion]}")