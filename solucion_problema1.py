# ==============================================================================
# UNAD - Universidad Nacional Abierta y a Distancia
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Curso: Fundamentos de Programación (Código: 213022)
# Grupo: 675
# Nombre del estudiante: Jacobo Bernal Aristizabal
# Código fuente: Autoría propia
# Fase 5 - Evaluación Final POA
#
# Solución al Problema 1: Evaluación del Nivel de Compromiso de Clientes
# ==============================================================================

def clasificar_compromiso(duracion: float, clics: int) -> str:
    """
    Calcula el nivel de compromiso de una sesión digital según las reglas:
    - "Alto": Duración > 180 segundos Y Clics > 8
    - "Bajo": Duración < 60 segundos O Clics < 3
    - "Medio": Cualquier otro caso
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

def generar_informe(matriz_sesiones: list) -> None:
    """
    Recorre la matriz de sesiones e imprime el informe en consola.
    """
    print("=" * 60)
    print("      INFORME DE COMPROMISO DE CLIENTES - PLATAFORMA DIGITAL      ")
    print("=" * 60)
    print(f"{'ID Cliente':<15} | {'Duración (s)':<15} | {'Clics':<10} | {'Clasificación':<15}")
    print("-" * 60)

    total = len(matriz_sesiones)
    conteos = {"Alto": 0, "Medio": 0, "Bajo": 0}

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        conteos[nivel] += 1

        print(f"{id_cliente:<15} | {duracion:<15.1f} | {clics:<10} | {nivel:<15}")

    print("=" * 60)
    print("Resumen Consolidado:")
    print(f" Total de sesiones analizadas: {total}")
    print(f"  - Sesiones Alto Compromiso:  {conteos['Alto']}")
    print(f"  - Sesiones Medio Compromiso: {conteos['Medio']}")
    print(f"  - Sesiones Bajo Compromiso:  {conteos['Bajo']}")
    print("=" * 60)

def main():
    # Matriz con al menos 5 sesiones de clientes: [ID Cliente, Duración (s), Clics]
    sesiones_clientes = [
        ["CLI-101", 240, 12],  # Alto (Duración > 180 y Clics > 8)
        ["CLI-102", 45, 6],    # Bajo (Duración < 60)
        ["CLI-103", 150, 5],   # Medio (Caso general)
        ["CLI-104", 200, 2],    # Bajo (Clics < 3)
        ["CLI-105", 195, 10],   # Alto (Duración > 180 y Clics > 8)
        ["CLI-106", 90, 4]     # Medio (Caso general)
    ]

    generar_informe(sesiones_clientes)

if __name__ == "__main__":
    main()
