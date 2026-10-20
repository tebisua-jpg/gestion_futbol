"""Endpoints del módulo Jugadores."""

from typing import Annotated

from fastapi import APIRouter, Path, Query, status

from app.dependencias import ServicioJugadoresDep
from app.esquemas.jugador import EstadoJugador, Jugador, JugadorBase, Posicion
from app.routers.respuestas import RESPUESTA_404, RESPUESTA_409, RESPUESTAS_404_409

router = APIRouter(prefix="/jugadores", tags=["Jugadores"])

IdJugador = Annotated[int, Path(ge=1, description="Identificador del jugador.", examples=[1])]


@router.post(
    "",
    response_model=Jugador,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un jugador",
    description="Crea un jugador nuevo. El número de camiseta debe ser único en el plantel.",
    responses=RESPUESTA_409,
)
def crear_jugador(datos: JugadorBase, servicio: ServicioJugadoresDep):
    return servicio.crear(datos)


@router.get(
    "",
    response_model=list[Jugador],
    summary="Listar jugadores",
    description="Devuelve todos los jugadores. Se puede filtrar por posición y por estado.",
)
def listar_jugadores(
    servicio: ServicioJugadoresDep,
    posicion: Annotated[Posicion | None, Query(description="Filtrar por posición.")] = None,
    estado: Annotated[EstadoJugador | None, Query(description="Filtrar por estado.")] = None,
):
    return servicio.listar(posicion=posicion, estado=estado)


@router.get(
    "/{jugador_id}",
    response_model=Jugador,
    summary="Obtener un jugador por id",
    responses=RESPUESTA_404,
)
def obtener_jugador(jugador_id: IdJugador, servicio: ServicioJugadoresDep):
    return servicio.obtener(jugador_id)


@router.put(
    "/{jugador_id}",
    response_model=Jugador,
    summary="Actualizar un jugador",
    description="Reemplaza todos los datos del jugador (se deben enviar todos los campos).",
    responses=RESPUESTAS_404_409,
)
def actualizar_jugador(jugador_id: IdJugador, datos: JugadorBase, servicio: ServicioJugadoresDep):
    return servicio.actualizar(jugador_id, datos)


@router.delete(
    "/{jugador_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un jugador",
    description="Elimina el jugador. No se permite si tiene asistencias o estadísticas asociadas.",
    responses=RESPUESTAS_404_409,
)
def eliminar_jugador(jugador_id: IdJugador, servicio: ServicioJugadoresDep):
    servicio.eliminar(jugador_id)
