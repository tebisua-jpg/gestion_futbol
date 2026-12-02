"""Endpoints del módulo Partidos."""

from typing import Annotated

from fastapi import APIRouter, Path, Query, status

from app.dependencias import ServicioPartidosDep
from models.partido import Partido, PartidoBase
from routers.respuestas import RESPUESTA_404, RESPUESTAS_404_409

router = APIRouter(prefix="/partidos", tags=["Partidos"])

IdPartido = Annotated[int, Path(ge=1, description="Identificador del partido.", examples=[1])]


@router.post(
    "",
    response_model=Partido,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un partido",
)
def crear_partido(datos: PartidoBase, servicio: ServicioPartidosDep):
    return servicio.crear(datos)


@router.get(
    "",
    response_model=list[Partido],
    summary="Listar partidos",
    description="Devuelve los partidos. Se puede filtrar por rival y por competencia (texto parcial).",
)
def listar_partidos(
    servicio: ServicioPartidosDep,
    rival: Annotated[str | None, Query(description="Parte del nombre del rival.")] = None,
    competencia: Annotated[
        str | None, Query(description="Parte del nombre de la competencia.")
    ] = None,
):
    return servicio.listar(rival=rival, competencia=competencia)


@router.get(
    "/{partido_id}",
    response_model=Partido,
    summary="Obtener un partido por id",
    responses=RESPUESTA_404,
)
def obtener_partido(partido_id: IdPartido, servicio: ServicioPartidosDep):
    return servicio.obtener(partido_id)


@router.put(
    "/{partido_id}",
    response_model=Partido,
    summary="Actualizar un partido",
    description=(
        "Reemplaza todos los datos del partido. Los goles a favor no pueden ser "
        "menores que los goles ya atribuidos a jugadores en las estadísticas."
    ),
    responses=RESPUESTAS_404_409,
)
def actualizar_partido(partido_id: IdPartido, datos: PartidoBase, servicio: ServicioPartidosDep):
    return servicio.actualizar(partido_id, datos)


@router.delete(
    "/{partido_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un partido",
    description="Elimina el partido. No se permite si tiene estadísticas de jugadores registradas.",
    responses=RESPUESTAS_404_409,
)
def eliminar_partido(partido_id: IdPartido, servicio: ServicioPartidosDep):
    servicio.eliminar(partido_id)
