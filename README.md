# Laboratorio Pipeline de Fechas

Micro-proyecto de la Tarea 1 del curso **CI/CD para Workflows de Datos con Python**.

**Autor:** Jeshua Romero Guadarrama

## Descripcion

Modulo de normalizacion de cadenas de fecha al formato ISO estandar (`YYYY-MM-DD`).
Sirve para limpiar los datos antes de cargarlos al Data Warehouse, ya que los sistemas
transaccionales envian las fechas con espacios sobrantes o separadores distintos.

## Estructura del proyecto

- `date_utils.py`: contiene la funcion `normalizar_fecha(cadena_fecha)`.
- `test_date_utils.py`: pruebas automaticas con pytest.
- `.gitignore`: exclusiones del entorno virtual y de la cache de compilacion.

## Como ejecutar las pruebas

```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install pytest
pytest -v
```
