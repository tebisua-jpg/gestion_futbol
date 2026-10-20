"""Esquemas del módulo Jugadores."""

import re
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field, field_validator

PATRON_NOMBRE = re.compile(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ' .-]+")
PATRON_FOTO = re.compile(
    r"(https?://\S+|[\w./\\-]+\.(jpg|jpeg|png|webp|gif))", re.IGNORECASE
)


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


class JugadorBase(BaseModel):
    """Datos que se envían para crear o actualizar un jugador."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        json_schema_extra={
            "example": {
                "nombre_completo": "Andrés Felipe Castro",
                "edad": 24,
                "posicion": "delantero",
                "numero_camiseta": 9,
                "estatura": 1.80,
                "peso": 75.5,
                "foto": "https://ejemplo.com/fotos/castro.jpg",
                "estado": "activo",
            }
        },
    )

    nombre_completo: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Nombre y apellido del jugador.",
        examples=["Andrés Felipe Castro"],
    )
    edad: int = Field(..., ge=14, le=50, description="Edad en años (14 a 50).")
    posicion: Posicion = Field(..., description="Posición de juego.")
    numero_camiseta: int = Field(
        ..., ge=1, le=99, description="Número de camiseta (1 a 99, único en el plantel)."
    )
    estatura: float = Field(
        ..., ge=1.40, le=2.20, description="Estatura en metros (1.40 a 2.20)."
    )
    peso: float = Field(..., ge=40, le=130, description="Peso en kilogramos (40 a 130).")
    foto: str | None = Field(
        default=None,
        max_length=300,
        description="URL (http/https) o ruta de una imagen (jpg, jpeg, png, webp, gif). Opcional.",
    )
    estado: EstadoJugador = Field(
        default=EstadoJugador.ACTIVO, description="Estado del jugador."
    )

    @field_validator("nombre_completo")
    @classmethod
    def validar_nombre(cls, valor: str) -> str:
        valor = " ".join(valor.split())
        if len(valor.split(" ")) < 2:
            raise ValueError("El nombre completo debe incluir al menos nombre y apellido.")
        if not PATRON_NOMBRE.fullmatch(valor):
            raise ValueError(
                "El nombre solo puede contener letras, espacios, apóstrofes, puntos y guiones."
            )
        return valor

    @field_validator("foto")
    @classmethod
    def validar_foto(cls, valor: str | None) -> str | None:
        if valor is None:
            return None
        valor = valor.strip()
        if not valor:
            return None
        if not PATRON_FOTO.fullmatch(valor):
            raise ValueError(
                "La foto debe ser una URL http(s) o la ruta de una imagen "
                "(jpg, jpeg, png, webp o gif)."
            )
        return valor


class Jugador(JugadorBase):
    """Jugador almacenado (incluye el identificador asignado por el sistema)."""

    id: int = Field(..., ge=1, description="Identificador único del jugador.")
