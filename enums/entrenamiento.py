from enum import Enum

class TipoEntrenamiento(str, Enum):
    """Tipos de sesión de entrenamiento."""

    FISICO = "fisico"
    TECNICO = "tecnico"
    TACTICO = "tactico"
    RECUPERACION = "recuperacion"
    PORTEROS = "porteros"
    BALON_PARADO = "balon_parado"

