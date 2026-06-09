def normalizar_fecha(cadena_fecha):
    # Si la cadena llega vacia o como None, no hay nada que limpiar
    if not cadena_fecha:
        return None

    # Eliminamos los espacios corruptos del inicio y del final
    cadena_limpia = cadena_fecha.strip()

    # Cambiamos los separadores alternativos (diagonales) por guiones del estandar ISO
    cadena_limpia = cadena_limpia.replace('/', '-')

    return cadena_limpia
