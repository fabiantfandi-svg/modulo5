# Definir los alumnos como diccionarios diferentes
alumno1 = {"nombre": "Juan", "apellido": "Pérez", "notas": [8, 9, 7, 6, 8]}
alumno2 = {"nombre": "María", "apellido": "García", "notas": [9, 8, 9, 7, 9]}
alumno3 = {"nombre": "Pedro", "apellido": "Martínez", "notas": [7, 6, 8, 9, 7]}
alumno4 = {"nombre": "Ana", "apellido": "Rodríguez", "notas": [8, 7, 9, 8, 6]}
alumno5 = {"nombre": "Luis", "apellido": "González", "notas": [9, 9, 8, 7, 8]}
# Definir los alumnos como diccionarios diferentes
alumno1 = {"nombre": "Juan", "apellido": "Pérez", "notas": [8, 9, 7, 6, 8]}
alumno2 = {"nombre": "María", "apellido": "García", "notas": [9, 8, 9, 7, 9]}
alumno3 = {"nombre": "Pedro", "apellido": "Martínez", "notas": [7, 6, 8, 9, 7]}
alumno4 = {"nombre": "Ana", "apellido": "Rodríguez", "notas": [8, 7, 9, 8, 6]}
alumno5 = {"nombre": "Luis", "apellido": "González", "notas": [9, 9, 8, 7, 8]}
# Calcular el promedio de notas para cada alumno
alumnos = [alumno1, alumno2, alumno3, alumno4, alumno5]
for i, alumno in enumerate(alumnos):
    promedio = sum(alumno["notas"]) / len(alumno["notas"])
    print(f"Alumno {i+1}: {alumno['nombre']} {alumno['apellido']}")
    print(f"Notas: {alumno['notas']}")
    print(f"Promedio: {promedio:.2f}")
    print("------------------------")