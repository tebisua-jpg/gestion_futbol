"""Dependencias de FastAPI: construyen los servicios a partir del almacén CSV."""

from typing import Annotated

from fastapi import Depends, Request

from app.repositorios.almacen import Almacen
from app.servicios.asistencias import ServicioAsistencias
from app.servicios.entrenamientos import ServicioEntrenamientos
from app.servicios.estadisticas import ServicioEstadisticas
from app.servicios.jugadores import ServicioJugadores
from app.servicios.partidos import ServicioPartidos
from app.servicios.reportes import ServicioReportes


def obtener_almacen(request: Request) -> Almacen:
    """Devuelve el almacén creado al iniciar la aplicación."""
    return request.app.state.almacen


AlmacenDep = Annotated[Almacen, Depends(obtener_almacen)]


def obtener_servicio_jugadores(almacen: AlmacenDep) -> ServicioJugadores:
    return ServicioJugadores(almacen)


def obtener_servicio_entrenamientos(almacen: AlmacenDep) -> ServicioEntrenamientos:
    return ServicioEntrenamientos(almacen)


def obtener_servicio_asistencias(almacen: AlmacenDep) -> ServicioAsistencias:
    return ServicioAsistencias(almacen)


def obtener_servicio_partidos(almacen: AlmacenDep) -> ServicioPartidos:
    return ServicioPartidos(almacen)


def obtener_servicio_estadisticas(almacen: AlmacenDep) -> ServicioEstadisticas:
    return ServicioEstadisticas(almacen)


def obtener_servicio_reportes(almacen: AlmacenDep) -> ServicioReportes:
    return ServicioReportes(almacen)


ServicioJugadoresDep = Annotated[ServicioJugadores, Depends(obtener_servicio_jugadores)]
ServicioEntrenamientosDep = Annotated[
    ServicioEntrenamientos, Depends(obtener_servicio_entrenamientos)
]
ServicioAsistenciasDep = Annotated[ServicioAsistencias, Depends(obtener_servicio_asistencias)]
ServicioPartidosDep = Annotated[ServicioPartidos, Depends(obtener_servicio_partidos)]
ServicioEstadisticasDep = Annotated[ServicioEstadisticas, Depends(obtener_servicio_estadisticas)]
ServicioReportesDep = Annotated[ServicioReportes, Depends(obtener_servicio_reportes)]
