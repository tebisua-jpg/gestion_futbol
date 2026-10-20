"""Endpoints del módulo Entrenamientos."""

from typing import Annotated

from fastapi import APIRouter, Path, status

from app.dependencias import ServicioEntrenamientosDep
from app.esquemas.entrenamiento import Entrenamiento, EntrenamientoBase
from app.routers.respuestas import RESPUESTA_404, RESPUESTAS_404_409

router = APIRouter(prefix="/entrenamientos", tags=["Entrenamientos"])

IdEntrenamiento = Annotated[
    int, Path(ge=1, description="Identificador del entrenamiento.", examples=[1])
]


@router.post(
    "",
    response_model=Entrenamiento,
    status_code=status.HTTP_201_CREATED,
    summary="Registrar un entrenamiento",
)
def crear_entrenamiento(datos: EntrenamientoBase, servicio: ServicioEntrenamientosDep):
    return servicio.crear(datos)


@router.get(
    "",
    response_model=list[Entrenamiento],
    summary="Listar entrenamientos",
)
def listar_entrenamientos(servicio: ServicioEntrenamientosDep):
    return servicio.listar()


@router.get(
    "/{entrenamiento_id}",
    response_model=Entrenamiento,
    summary="Obtener un entrenamiento por id",
    responses=RESPUESTA_404,
)
def obtener_entrenamiento(entrenamiento_id: IdEntrenamiento, servicio: ServicioEntrenamientosDep):
    return servicio.obtener(entrenamiento_id)


@router.put(
    "/{entrenamiento_id}",
    response_model=Entrenamiento,
    summary="Actualizar un entrenamiento",
    description="Reemplaza todos los datos del entrenamiento (se deben enviar todos los campos).",
    responses=RESPUESTA_404,
)
def actualizar_entrenamiento(
    entrenamiento_id: IdEntrenamiento,
    datos: EntrenamientoBase,
    servicio: ServicioEntrenamientosDep,
):
    return servicio.actualizar(entrenamiento_id, datos)


@router.delete(
    "/{entrenamiento_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Eliminar un entrenamiento",
    description="Elimina el entrenamiento. No se permite si tiene asistencias registradas.",
    responses=RESPUESTAS_404_409,
)
def eliminar_entrenamiento(entrenamiento_id: IdEntrenamiento, servicio: ServicioEntrenamientosDep):
    servicio.eliminar(entrenamiento_id)
