import os
os.system("cls")

estudiantes = []

def agregar(nombre, nota):
    estudiante = {"nombre": nombre, "nota": nota}
    estudiantes.append(estudiante)


def promedio():
    if len(estudiantes) == 0:
        return 0
    total_notas = sum(estudiante['nota'] for estudiante in estudiantes)
    promedio = total_notas / len(estudiantes)
    return promedio

def mostrar():
    for estudiante in estudiantes:
        print(f"Nombre: {estudiante['nombre']}, Nota: {estudiante['nota']}")


agregar("Santiago Sanabria", 3.0)
agregar("Pedro Vasquez", 4.5)
agregar("Fabian Vargas", 3.8)

print("Los estudiantes son")
mostrar()

calcular_promedio = promedio()
print(f"Promedio general: {calcular_promedio}")



   



