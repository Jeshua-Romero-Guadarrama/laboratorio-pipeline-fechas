# Autor: Jeshua Romero Guadarrama
# Tarea 1: CI/CD e Ingesta Coherente de Datos
# Curso: CI/CD para Workflows de Datos con Python


def normalizar_fecha(cadena_fecha):
    """
    Normaliza una cadena de fecha al estandar ISO (YYYY-MM-DD).

    Limpia los espacios en blanco corruptos del inicio y del final, y unifica
    los separadores alternativos (diagonales y puntos) convirtiendolos en
    guiones. Asi se evitan las anomalias que generan los sistemas
    transaccionales antes de cargar los datos al Data Warehouse.

    Parametros:
        cadena_fecha: el texto con la fecha original a normalizar.

    Retorna:
        La cadena de fecha ya limpia, o None si la entrada esta vacia o es nula.
    """
    # Si la cadena llega vacia o como None, no hay nada que limpiar
    if not cadena_fecha:
        return None

    # Eliminamos los espacios corruptos del inicio y del final
    cadena_limpia = cadena_fecha.strip()

    # Unificamos los separadores: las diagonales y los puntos pasan a guiones ISO
    cadena_limpia = cadena_limpia.replace('/', '-').replace('.', '-')

    return cadena_limpia
