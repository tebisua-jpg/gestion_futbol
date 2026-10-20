"""Endpoints del módulo Estadísticas de partidos."""

from typing import Annotated

from fastapi import APIRouter, Path, Query, status

from app.dependencias import ServicioEstadisticasDep
from app.esquemas.estadistica import EstadisticaBase, EstadisticaPartido
from app.routers.respuestas import RESPUESTA_404, RESPUESTAS_404_409

router = APIRouter(prefix="/estadisticas", tags=["Estadísticas de partidos"])

IdEstadistica = Annotated[
    int, Path(ge=1, description="Identificador de la estadística.", examples=[1])
]


@router.post(
    "",
    response_model=EstadisticaPartido,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar la estadística de un jugador en un partido",
    description=(
        "El jugador y el partido deben existir. Solo se permite una estadística por "
        "jugador y partido, y la suma de goles de los jugadores no puede superar los "
        "goles a favor del partido."
    ),
    responses=RESPUESTAS_404_409,
)
def crear_estadistica(datos: EstadisticaBase, servicio: ServicioEstadisticasDep):
    return servicio.crear(datos)


@router.get(
    "",
    response_model=list[EstadisticaPartido],
    summary="Listar estadísticas",
    description="Devuelve todas las estadísticas. Se puede filtrar por jugador y por partido.",
)
def listar_estadisticas(
    servicio: ServicioEstadisticasDep,
    jugador_id: Annotated[int | None, Query(ge=1, description="Filtrar por jugador.")] = None,
    partido_id: Annotated[int | None, Query(ge=1, description="Filtrar por partido.")] = None,
):
    return servicio.listar(jugador_id=jugador_id, partido_id=partido_id)


@router.get(
    "/{estadistica_id}",
    response_model=EstadisticaPartido,
    summary="Obtener una estadística por id",
    responses=RESPUESTA_404,
)
def obtener_estadistica(estadistica_id: IdEstadistica, servicio: ServicioEstadisticasDep):
    return servicio.obtener(estadistica_id)


@router.put(
    "/{estadistica_id}",
    response_model=EstadisticaPartido,
    summary="Actualizar una estadística",
    description="Reemplaza todos los datos de la estadística (se deben enviar todos los campos).",
    responses=RESPUESTAS_404_409,
)
def actualizar_estadistica(
    estadistica_id: IdEstadistica, datos: EstadisticaBase, servicio: ServicioEstadisticasDep
):
    return servicio.actualizar(estadistica_id, datos)


@router.delete(
    "/{estadistica_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar una estadística",
    responses=RESPUESTA_404,
)
def eliminar_estadistica(estadistica_id: IdEstadistica, servicio: ServicioEstadisticasDep):
    servicio.eliminar(estadistica_id)
