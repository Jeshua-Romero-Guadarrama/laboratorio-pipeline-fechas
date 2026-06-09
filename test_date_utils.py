# Autor: Jeshua Romero Guadarrama
# Tarea 1: CI/CD e Ingesta Coherente de Datos
# Curso: CI/CD para Workflows de Datos con Python

from date_utils import normalizar_fecha


def test_normalizar_fecha_espacios():
    # Caso 1: comprobar la limpieza de cadenas con espacios flotantes
    assert normalizar_fecha("   2026-06-05   ") == "2026-06-05"


def test_normalizar_fecha_separadores():
    # Caso 2: comprobar la conversion de diagonales al estandar ISO
    assert normalizar_fecha("2026/06/05") == "2026-06-05"


def test_normalizar_fecha_vacia():
    # Caso 3: una cadena vacia o nula debe devolver None
    assert normalizar_fecha("") is None
    assert normalizar_fecha(None) is None
