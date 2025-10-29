alumnos = ["Lucas", "Maria", "Juan", "Pedro", "Ana"]

# termina en
alumnosA = alumnos[:3] # alumnos de 0 a 3

# empieza en
alumnosB = alumnos[-1:] # es el ultimo alumno

# agarra los ultimos 4 alumnos pero no muestra los ultimos 2
alumnosBe = alumnos[-4 : -2] # empieza -4, termina -2

# empieza : termina : va de 2 en 2
alumnosC = alumnos[0:3:2]

# no dice donde empieza ni donde termina, solo q va de 2 en 2
alumnosD = alumnos[::2]

# leer lista alreves
alumnosE = alumnos[5 : 0 : -1] #pero no solemos saber la cant de elementos

for i in range(len(alumnos)):
    print(i) # 0 ,1 , 2, 3, 4