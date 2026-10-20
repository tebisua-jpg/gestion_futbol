"""Esquemas del módulo Estadísticas de partidos."""

from pydantic import BaseModel, ConfigDict, Field, model_validator


class EstadisticaBase(BaseModel):
    """Datos que se envían para registrar o actualizar la estadística de un jugador en un partido."""

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "jugador_id": 1,
                "partido_id": 1,
                "minutos_jugados": 90,
                "goles": 1,
                "asistencias": 0,
                "remates": 3,
                "pases_completados": 25,
                "tarjetas_amarillas": 0,
                "tarjetas_rojas": 0,
            }
        }
    )

    jugador_id: int = Field(..., ge=1, description="Id del jugador.")
    partido_id: int = Field(..., ge=1, description="Id del partido.")
    minutos_jugados: int = Field(..., ge=0, le=120, description="Minutos jugados (0 a 120).")
    goles: int = Field(..., ge=0, le=20, description="Goles anotados por el jugador.")
    asistencias: int = Field(
        ..., ge=0, le=20, description="Asistencias de gol dadas por el jugador."
    )
    remates: int = Field(..., ge=0, le=50, description="Remates al arco realizados.")
    pases_completados: int = Field(
        ..., ge=0, le=500, description="Pases completados con éxito."
    )
    tarjetas_amarillas: int = Field(..., ge=0, le=2, description="Tarjetas amarillas (0 a 2).")
    tarjetas_rojas: int = Field(..., ge=0, le=1, description="Tarjetas rojas (0 o 1).")

    @model_validator(mode="after")
    def validar_coherencia(self) -> "EstadisticaBase":
        if self.remates < self.goles:
            raise ValueError("Los remates no pueden ser menores que los goles anotados.")
        sin_jugar = self.minutos_jugados == 0
        con_acciones = any(
            (self.goles, self.asistencias, self.remates, self.pases_completados)
        )
        if sin_jugar and con_acciones:
            raise ValueError(
                "Un jugador con 0 minutos jugados no puede tener goles, asistencias, "
                "remates ni pases registrados."
            )
        return self


class EstadisticaPartido(EstadisticaBase):
    """Estadística almacenada."""

    id: int = Field(..., ge=1, description="Identificador único de la estadística.")
