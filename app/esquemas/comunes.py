"""Esquemas compartidos por varios módulos."""

from pydantic import BaseModel, Field


class MensajeError(BaseModel):
    """Estructura de las respuestas de error."""

    detalle: str = Field(..., description="Explicación del error.")
