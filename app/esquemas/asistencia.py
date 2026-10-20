"""Esquemas del módulo Asistencias (a entrenamientos)."""

from pydantic import BaseModel, ConfigDict, Field


class AsistenciaBase(BaseModel):
    """Datos que se envían para registrar o actualizar una asistencia."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {"jugador_id": 1, "entrenamiento_id": 1, "asistio": True}
        }
    )

    jugador_id: int = Field(..., ge=1, description="Id del jugador.")
    entrenamiento_id: int = Field(..., ge=1, description="Id del entrenamiento.")
    asistio: bool = Field(
        ..., description="Indica si el jugador asistió (true) o faltó (false)."
    )


class Asistencia(AsistenciaBase):
    """Asistencia almacenada."""

    id: int = Field(..., ge=1, description="Identificador único de la asistencia.")
