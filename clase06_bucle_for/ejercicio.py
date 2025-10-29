alumnos = ["Juan", "Ana", "Ariana", "Marcos", "Analia", "Valentin", "Aron"]

alumnosConA = []

cantidadConA = []

for alumno in alumnos:
    if (alumno.startswith("A")):
        print(alumno)

        alumnosConA.append(alumno) #añade nombres a la lista

        cantidadConA += 1 #contador 