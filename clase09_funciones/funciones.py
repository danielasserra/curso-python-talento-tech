#print("bienvenido")

# funcion simple
def saludar():
    print("bienvenido")

# llamar fn
saludar()

# estructura:
# palabra clave Def
# nombre de la fn
# parentesis
# dos puntos
# identacion
# snake_case

#funcion con parametro
def saludar_personas(nombre):
    print(f"bienvenidx {nombre}")

# nombre = input("ingrese su nombre: ")
# saludar_personas("Vero")
# saludar_personas("Thomi")
# saludar_personas("Luciano")
# saludar_personas(nombre)

def sumar(a,b):
    print(a+b)

# parametro generico
def saludar_alumno(alumno="Alumnx"):
    print(f"hola, {alumno}")

# print(saludar_alumno())
# print(saludar_alumno("Luna"))

def describir_persona(nombre, edad, ciudad):
    print(f"nombre: {nombre}, edad: {edad}, ciudad: {ciudad}")


#-------------------------
nombre = "Thomas"

def saludar():
    print(f"Hola {nombre}")

saludar()

#--------------
def saludar():
    global nombre
    nombre = "Katy"
    print(f"Hola, {nombre}")

saludar()

productos =   [
    {"nombre": "jabon", "precio": 200},
    {"nombre": "pera", "precio": 200},
    {"nombre": "arroz", "precio": 200}]

