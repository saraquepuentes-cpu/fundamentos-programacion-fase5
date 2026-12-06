"""
Fase 5 - Evaluación Final POA
Fundamentos de Programación
Problema 1: Clasificación del nivel de compromiso de sesiones de clientes.
"""


def clasificar_compromiso(duracion: int, clics: int) -> str:
    """
    Determina el nivel de compromiso de una sesión según su duración (segundos)
    y número de clics realizados.
    """
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


def generar_informe(matriz_sesiones: list) -> list:
    """
    Recorre la matriz de sesiones usando una estructura repetitiva y construye
    una nueva lista con el ID del cliente y su clasificación final.
    """
    resultados = []

    for sesion in matriz_sesiones:
        id_cliente = sesion[0]
        duracion = sesion[1]
        clics = sesion[2]

        nivel = clasificar_compromiso(duracion, clics)
        resultados.append([id_cliente, nivel])

    return resultados


def mostrar_informe(resultados: list) -> None:
    """
    Presenta en pantalla el informe final con el ID del cliente y su
    clasificación de compromiso.
    """
    print("=" * 48)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 48)
    print(f"{'ID del Cliente':<20} | {'Nivel de Compromiso':<20}")
    print("-" * 48)

    for fila in resultados:
        id_cliente = fila[0]
        clasificacion = fila[1]
        print(f"{id_cliente:<20} | {clasificacion:<20}")

    print("=" * 48)


def main() -> None:
    """
    Función principal que define los datos iniciales y coordina la ejecución.
    """
    # Matriz inicial: [ID del Cliente, Duración en segundos, Número de clics]
    sesiones = [
        ["CLI-001", 240, 12],
        ["CLI-002", 45, 6],
        ["CLI-003", 120, 5],
        ["CLI-004", 190, 2],
        ["CLI-005", 180, 8],
        ["CLI-006", 310, 15],
    ]

    informe_compromiso = generar_informe(sesiones)
    mostrar_informe(informe_compromiso)


if __name__ == "__main__":
    main()
