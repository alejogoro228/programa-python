# ==============================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Alejandro Gómez Rojas - Grupo 300
# Problema 5: Horas trabajadas por un equipo durante la semana.
# Descripción: el programa recorre una matriz con las horas
# trabajadas por 4 recursos de lunes a viernes, calcula el total
# semanal de cada uno mediante una función y clasifica su jornada
# como "Sobretiempo" (más de 40 horas) u "Horario estándar".
# Paradigma: programación estructurada.
# ==============================================================

# --------------------------------------------------------------
# Constantes
# --------------------------------------------------------------
UMBRAL_HORAS = 40          # Límite de horas semanales
NUMERO_DIAS = 5            # Lunes a viernes

# --------------------------------------------------------------
# Datos iniciales: matriz de 4 recursos
# Formato de cada fila:
# [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
# --------------------------------------------------------------
horas_equipo = [
    ["Laura Pérez",    8, 9, 8, 10, 9],   # 44 horas
    ["Carlos Ruiz",    8, 8, 8, 8,  8],   # 40 horas
    ["Andrea Gómez",   7, 6, 8, 7,  6],   # 34 horas
    ["Julián Torres", 10, 9, 9, 8, 10],   # 46 horas
]


# --------------------------------------------------------------
# Función: calcular_jornada
# Recibe una fila de la matriz (un recurso).
# 1. Suma las horas de los 5 días (columnas 1 a 5).
# 2. Clasifica la jornada según el umbral de 40 horas.
# Retorna: el total de horas y la clasificación.
# --------------------------------------------------------------
def calcular_jornada(fila_recurso):
    total_horas = 0
    # Recorre las columnas de los días (la columna 0 es el nombre)
    for dia in range(1, NUMERO_DIAS + 1):
        total_horas = total_horas + fila_recurso[dia]

    # Clasificación de la jornada laboral
    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


# --------------------------------------------------------------
# Programa principal: recorre la matriz y muestra el informe
# --------------------------------------------------------------
print("=" * 60)
print("     INFORME SEMANAL DE HORAS TRABAJADAS POR RECURSO")
print("=" * 60)
print(f"{'Recurso':<18}{'Total horas':>12}   {'Clasificación':<20}")
print("-" * 60)

for fila in horas_equipo:
    nombre = fila[0]
    total, jornada = calcular_jornada(fila)
    print(f"{nombre:<18}{total:>12}   {jornada:<20}")

print("-" * 60)
print(f"Umbral de jornada estándar: {UMBRAL_HORAS} horas semanales")
print("=" * 60)