"""Punto de entrada de la aplicación FastAPI."""

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI

from app import __version__
from app.config import obtener_directorio_datos
from app.manejadores_errores import registrar_manejadores_de_errores
from app.repositorios.almacen import Almacen
from app.routers import asistencias, entrenamientos, estadisticas, jugadores, partidos, reportes

DESCRIPCION = """
API REST para administrar un equipo de fútbol: **jugadores**, **entrenamientos**,
**asistencias**, **partidos** y **estadísticas por partido**, con reportes de
rendimiento por jugador y del equipo completo.

### Características
* CRUD completo de los cinco módulos.
* Validación de datos con **Pydantic** (mensajes de error en español).
* Persistencia en archivos **CSV** dentro de la carpeta `datos/` (se crean solos).
* Reglas de integridad: números de camiseta únicos, referencias válidas entre módulos,
  una sola asistencia por jugador y entrenamiento, y goles de jugadores coherentes
  con el marcador del partido.
"""

ETIQUETAS = [
    {"name": "Jugadores", "description": "Gestión del plantel: datos físicos, posición y estado."},
    {"name": "Entrenamientos", "description": "Sesiones de entrenamiento realizadas."},
    {"name": "Asistencias", "description": "Asistencia de los jugadores a los entrenamientos."},
    {"name": "Partidos", "description": "Partidos jugados y su marcador."},
    {
        "name": "Estadísticas de partidos",
        "description": "Rendimiento individual de cada jugador en cada partido.",
    },
    {"name": "Reportes", "description": "Resúmenes de rendimiento y asistencia."},
    {"name": "General", "description": "Información básica y estado del servicio."},
]


@asynccontextmanager
async def ciclo_de_vida(app: FastAPI):
    """Al iniciar la app se crean (si no existen) la carpeta y los CSV."""
    app.state.almacen = Almacen(app.state.directorio_datos)
    yield


def crear_app(directorio_datos: Path | None = None) -> FastAPI:
    """Construye la aplicación.

    ``directorio_datos`` permite usar otra carpeta para los CSV (las pruebas
    usan una carpeta temporal para no tocar los datos reales).
    """
    app = FastAPI(
        title="Gestión de Entrenamientos y Estadísticas de Fútbol",
        description=DESCRIPCION,
        version=__version__,
        openapi_tags=ETIQUETAS,
        lifespan=ciclo_de_vida,
    )
    app.state.directorio_datos = (
        Path(directorio_datos) if directorio_datos else obtener_directorio_datos()
    )

    registrar_manejadores_de_errores(app)

    for modulo in (jugadores, entrenamientos, asistencias, partidos, estadisticas, reportes):
        app.include_router(modulo.router)

    @app.get("/", tags=["General"], summary="Información de la API")
    def raiz():
        return {
            "nombre": "Gestión de Entrenamientos y Estadísticas de Fútbol",
            "version": __version__,
            "documentacion": "/docs",
        }

    @app.get("/salud", tags=["General"], summary="Estado del servicio")
    def salud():
        return {"estado": "ok"}

    return app


app = crear_app()
