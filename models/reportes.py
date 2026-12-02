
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

    asistencias: int = Field(
        ..., description="Asistencias de gol totales."
    )

    promedio_minutos: float = Field(
        ..., description="Promedio de minutos por partido jugado."
    )

    porcentaje_asistencia: float = Field(
        ..., description="Porcentaje de asistencia a entrenamientos."
    )

    entrenamientos_registrados: int = Field(
        ..., description="Entrenamientos con asistencia registrada."
    )

    entrenamientos_asistidos: int = Field(
        ..., description="Entrenamientos a los que el jugador asistió."
    )


class ReporteEquipo(BaseModel):
    """Resumen general del rendimiento deportivo del equipo."""

    cantidad_jugadores: int = Field(
        ..., description="Total de jugadores registrados."
    )

    total_partidos: int = Field(
        ..., description="Total de partidos registrados."
    )

    goles_totales: int = Field(
        ..., description="Total de goles a favor."
    )

    goles_contra_totales: int = Field(
        ..., description="Total de goles en contra."
    )

    asistencias_totales: int = Field(
        ..., description="Total de asistencias de gol."
    )

    porcentaje_asistencia_promedio: float = Field(
        ..., description="Promedio de asistencia de jugadores con registros."
    )

    jugadores_activos: int = Field(
        default=0, description="Cantidad de jugadores activos."
    )

    jugadores_inactivos: int = Field(
        default=0, description="Cantidad de jugadores inactivos."
    )

    total_entrenamientos: int = Field(
        default=0, description="Total de entrenamientos registrados."
    )

    partidos_ganados: int = Field(
        default=0, description="Cantidad de victorias."
    )

    partidos_empatados: int = Field(
        default=0, description="Cantidad de empates."
    )

    partidos_perdidos: int = Field(
        default=0, description="Cantidad de derrotas."
    )

    diferencia_goles: int = Field(
        default=0, description="Diferencia entre goles a favor y en contra."
    )

    porcentaje_victorias: float = Field(
        default=0.0, description="Porcentaje de partidos ganados."
    )
