"""Esquemas del módulo Partidos."""

from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class PartidoBase(BaseModel):
    """Datos que se envían para crear o actualizar un partido."""

    model_config = ConfigDict(
        str_strip_whitespace=True,
        json_schema_extra={
            "example": {
                "rival": "Deportivo Cali",
                "competencia": "Liga BetPlay",
                "fecha": "2026-10-04",
                "goles_favor": 2,
                "goles_contra": 1,
            }
        },
    )

    rival: str = Field(..., min_length=2, max_length=80, description="Equipo rival.")
    competencia: str = Field(
        ..., min_length=2, max_length=80, description="Competencia o torneo."
    )
    fecha: date = Field(..., description="Fecha del partido (AAAA-MM-DD).")
    goles_favor: int = Field(..., ge=0, le=30, description="Goles anotados por el equipo.")
    goles_contra: int = Field(..., ge=0, le=30, description="Goles recibidos por el equipo.")


class Partido(PartidoBase):
    """Partido almacenado."""

    id: int = Field(..., ge=1, description="Identificador único del partido.")
