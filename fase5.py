# Nombre: Karen Gabriela Aza Arellano
# Grupo: 213022_570
# Programa: Ingeniería Electrónica
# Código Fuente: Autoría propia
# Problema 5
# Fundamentos de Programación
# ---------------------------------------------

# Matriz con información de los recursos
# [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

recursos = [
    ["Carlos", 8, 9, 8, 10, 9],
    ["María", 7, 8, 8, 7, 8],
    ["Andrés", 10, 9, 9, 8, 10],
    ["Luisa", 6, 7, 8, 7, 6]
]

# Función para calcular total de horas
# y clasificar la jornada

def calcular_jornada(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Mostrar resultados
print("======================================")
print("REPORTE DE HORAS TRABAJADAS")
print("======================================")

for recurso in recursos:

    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_jornada(horas)

    print(f"\nRecurso: {nombre}")
    print(f"Total de horas: {total}")
    print(f"Clasificación: {clasificacion}")

print("\nProceso finalizado correctamente.")
