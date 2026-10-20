"""Configuración de la aplicación."""

import os
from pathlib import Path

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
DIRECTORIO_DATOS_POR_DEFECTO = RAIZ_PROYECTO / "datos"


def obtener_directorio_datos() -> Path:
    """Devuelve la carpeta donde se guardan los archivos CSV.

    Se puede cambiar con la variable de entorno ``DIRECTORIO_DATOS``.
    """
    valor = os.getenv("DIRECTORIO_DATOS")
    return Path(valor) if valor else DIRECTORIO_DATOS_POR_DEFECTO
