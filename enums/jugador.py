from enum import Enum

class Posicion(str, Enum):
    """Posiciones de juego."""

    PORTERO = "portero"
    DEFENSA = "defensa"
    MEDIOCAMPISTA = "mediocampista"
    DELANTERO = "delantero"


class EstadoJugador(str, Enum):
    """Estado actual del jugador dentro del plantel."""

    ACTIVO = "activo"
    LESIONADO = "lesionado"
    SUSPENDIDO = "suspendido"
    INACTIVO = "inactivo"

