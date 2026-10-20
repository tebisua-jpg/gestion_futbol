"""Endpoints de reportes."""

from typing import Annotated

from fastapi import APIRouter, Path

from app.dependencias import ServicioReportesDep
from app.esquemas.reportes import ReporteEquipo, ReporteJugador
from app.routers.respuestas import RESPUESTA_404

router = APIRouter(prefix="/reportes", tags=["Reportes"])


@router.get(
    "/jugador/{jugador_id}",
    response_model=ReporteJugador,
    summary="Reporte de un jugador",
    description=(
        "Muestra el nombre, los partidos jugados, los goles, las asistencias de gol, "
        "el promedio de minutos por partido y el porcentaje de asistencia a entrenamientos."
    ),
    responses=RESPUESTA_404,
)
def reporte_jugador(
    jugador_id: Annotated[int, Path(ge=1, description="Identificador del jugador.", examples=[1])],
    servicio: ServicioReportesDep,
):
    return servicio.reporte_jugador(jugador_id)


@router.get(
    "/equipo",
    response_model=ReporteEquipo,
    summary="Reporte general del equipo",
    description=(
        "Muestra la cantidad de jugadores, el total de partidos, los goles totales, "
        "las asistencias de gol totales y el porcentaje de asistencia promedio a entrenamientos."
    ),
)
def reporte_equipo(servicio: ServicioReportesDep):
    return servicio.reporte_equipo()
