"""Esquemas del módulo Entrenamientos."""

from datetime import date
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class TipoEntrenamiento(str, Enum):
    """Tipos de sesión de entrenamiento."""

    FISICO = "fisico"
    TECNICO = "tecnico"
    TACTICO = "tactico"
    RECUPERACION = "recuperacion"
    PORTEROS = "porteros"
    BALON_PARADO = "balon_parado"


class EntrenamientoBase(BaseModel):
    """Datos que se envían para crear o actualizar un entrenamiento."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        json_schema_extra={
            "example": {
                "fecha": "2026-10-05",
                "tipo_entrenamiento": "fisico",
                "duracion_minutos": 90,
                "descripcion": "Trabajo de resistencia aeróbica y fuerza.",
            }
        },
    )

    fecha: date = Field(..., description="Fecha del entrenamiento (AAAA-MM-DD).")
    tipo_entrenamiento: TipoEntrenamiento = Field(
        ..., description="Tipo de entrenamiento."
    )
    duracion_minutos: int = Field(
        ..., ge=15, le=240, description="Duración en minutos (15 a 240)."
    )
    descripcion: str = Field(
        ..., min_length=5, max_length=500, description="Descripción de la sesión."
    )


class Entrenamiento(EntrenamientoBase):
    """Entrenamiento almacenado."""

    id: int = Field(..., ge=1, description="Identificador único del entrenamiento.")
