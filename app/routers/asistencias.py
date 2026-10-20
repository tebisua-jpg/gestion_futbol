"""Endpoints del módulo Asistencias."""

from typing import Annotated

from fastapi import APIRouter, Path, Query, status

from app.dependencias import ServicioAsistenciasDep
from app.esquemas.asistencia import Asistencia, AsistenciaBase
from app.routers.respuestas import RESPUESTA_404, RESPUESTAS_404_409

router = APIRouter(prefix="/asistencias", tags=["Asistencias"])

IdAsistencia = Annotated[int, Path(ge=1, description="Identificador de la asistencia.", examples=[1])]


@router.post(
    "",
    response_model=Asistencia,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar una asistencia",
    description=(
        "Registra si un jugador asistió o no a un entrenamiento. El jugador y el "
        "entrenamiento deben existir y no puede haber dos registros para la misma pareja."
    ),
    responses=RESPUESTAS_404_409,
)
def crear_asistencia(datos: AsistenciaBase, servicio: ServicioAsistenciasDep):
    return servicio.crear(datos)


@router.get(
    "",
    response_model=list[Asistencia],
    summary="Listar asistencias",
    description="Devuelve todas las asistencias. Se puede filtrar por jugador y por entrenamiento.",
)
def listar_asistencias(
    servicio: ServicioAsistenciasDep,
    jugador_id: Annotated[int | None, Query(ge=1, description="Filtrar por jugador.")] = None,
    entrenamiento_id: Annotated[
        int | None, Query(ge=1, description="Filtrar por entrenamiento.")
    ] = None,
):
    return servicio.listar(jugador_id=jugador_id, entrenamiento_id=entrenamiento_id)


@router.get(
    "/{asistencia_id}",
    response_model=Asistencia,
    summary="Obtener una asistencia por id",
    responses=RESPUESTA_404,
)
def obtener_asistencia(asistencia_id: IdAsistencia, servicio: ServicioAsistenciasDep):
    return servicio.obtener(asistencia_id)


@router.put(
    "/{asistencia_id}",
    response_model=Asistencia,
    summary="Actualizar una asistencia",
    description="Reemplaza todos los datos de la asistencia (se deben enviar todos los campos).",
    responses=RESPUESTAS_404_409,
)
def actualizar_asistencia(
    asistencia_id: IdAsistencia, datos: AsistenciaBase, servicio: ServicioAsistenciasDep
):
    return servicio.actualizar(asistencia_id, datos)


@router.delete(
    "/{asistencia_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar una asistencia",
    responses=RESPUESTA_404,
)
def eliminar_asistencia(asistencia_id: IdAsistencia, servicio: ServicioAsistenciasDep):
    servicio.eliminar(asistencia_id)
