"""Endpoints del módulo Jugadores."""

from typing import Annotated

from fastapi import APIRouter, Path, Query, status

from app.dependencias import ServicioJugadoresDep
from models.jugador import EstadoJugador, Jugador, JugadorBase, Posicion
from routers.respuestas import RESPUESTA_400, RESPUESTA_404, RESPUESTA_409, RESPUESTAS_404_409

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
    "/buscar",
    response_model=list[Jugador],
    summary="Buscar jugadores por nombre o número de camiseta",
    description=(
        "Busca por parte del nombre (sin distinguir mayúsculas ni tildes) y/o por número "
        "de camiseta. Se debe indicar al menos un criterio."
    ),
    responses=RESPUESTA_400,
)
def buscar_jugadores(
    servicio: ServicioJugadoresDep,
    nombre: Annotated[
        str | None, Query(max_length=100, description="Parte del nombre. Ej.: 'andres'.")
    ] = None,
    numero_camiseta: Annotated[
        int | None, Query(ge=1, le=99, description="Número de camiseta exacto.")
    ] = None,
):
    return servicio.buscar(nombre=nombre, numero_camiseta=numero_camiseta)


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
    response_model=Jugador,
    summary="Dar de baja a un jugador (borrado lógico)",
    description=(
        "Por defecto el jugador **no se borra**: pasa al estado `inactivo` y se conserva su "
        "histórico (asistencias y estadísticas). Con `permanente=true` se elimina "
        "definitivamente, pero solo si no tiene asistencias ni estadísticas asociadas."
    ),
    responses=RESPUESTAS_404_409,
)
def eliminar_jugador(
    jugador_id: IdJugador,
    servicio: ServicioJugadoresDep,
    permanente: Annotated[
        bool, Query(description="Si es true, elimina definitivamente el registro.")
    ] = False,
):
    if permanente:
        return servicio.eliminar_permanente(jugador_id)
    return servicio.dar_de_baja(jugador_id)
