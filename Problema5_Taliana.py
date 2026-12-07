# Nombre: Taliana Causaya Camacho
# Curso: Fundamentos de Programación
# Fase 5 - Problema 5

empleados = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 9, 9, 9],
    ["Luisa", 7, 7.5, 8, 7.5, 7.5],
    ["Pedro", 8, 8.5, 9, 8.5, 8.5]
]

def calcular_jornada(empleado):
    total_horas = sum(empleado[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion

print("INFORME DE HORAS TRABAJADAS")

for empleado in empleados:
    total, clasificacion = calcular_jornada(empleado)

    print("Empleado:", empleado[0])
    print("Total de horas:", total)
    print("Clasificación:", clasificacion)
    print("-------------------------")
