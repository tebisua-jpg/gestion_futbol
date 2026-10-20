"""Esquemas de los reportes."""

from pydantic import BaseModel, Field


class ReporteJugador(BaseModel):
    """Resumen del rendimiento y la asistencia de un jugador."""

    jugador_id: int = Field(..., description="Id del jugador.")
    nombre_completo: str = Field(..., description="Nombre del jugador.")
    partidos_jugados: int = Field(
        ..., description="Partidos con al menos 1 minuto jugado."
    )
    goles: int = Field(..., description="Goles totales anotados.")
    asistencias: int = Field(..., description="Asistencias de gol totales.")
    promedio_minutos: float = Field(
        ..., description="Promedio de minutos por partido jugado."
    )
    porcentaje_asistencia: float = Field(
        ..., description="Porcentaje de asistencia a entrenamientos (0 a 100)."
    )
    entrenamientos_registrados: int = Field(
        ..., description="Entrenamientos con asistencia registrada para el jugador."
    )
    entrenamientos_asistidos: int = Field(
        ..., description="Entrenamientos a los que el jugador asistió."
    )


class ReporteEquipo(BaseModel):
    """Resumen general del equipo."""

    cantidad_jugadores: int = Field(..., description="Jugadores registrados.")
    total_partidos: int = Field(..., description="Partidos registrados.")
    goles_totales: int = Field(..., description="Goles a favor sumando todos los partidos.")
    goles_contra_totales: int = Field(..., description="Goles en contra sumando todos los partidos.")
    asistencias_totales: int = Field(
        ..., description="Asistencias de gol sumadas de todas las estadísticas."
    )
    porcentaje_asistencia_promedio: float = Field(
        ...,
        description=(
            "Promedio del porcentaje de asistencia a entrenamientos de los jugadores "
            "que tienen asistencias registradas (0 a 100)."
        ),
    )
