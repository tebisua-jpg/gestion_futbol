"""Fixtures compartidas: cada prueba usa una carpeta de datos temporal e independiente."""

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import crear_app
from pruebas.datos_prueba import datos_entrenamiento, datos_jugador, datos_partido


@pytest.fixture
def directorio_datos(tmp_path: Path) -> Path:
    return tmp_path / "datos"


@pytest.fixture
def cliente(directorio_datos: Path):
    """Cliente HTTP de prueba (ejecuta el inicio de la app, que crea los CSV)."""
    with TestClient(crear_app(directorio_datos)) as cliente_http:
        yield cliente_http


@pytest.fixture
def jugador(cliente: TestClient) -> dict:
    respuesta = cliente.post("/jugadores", json=datos_jugador())
    assert respuesta.status_code == 201
    return respuesta.json()


@pytest.fixture
def entrenamiento(cliente: TestClient) -> dict:
    respuesta = cliente.post("/entrenamientos", json=datos_entrenamiento())
    assert respuesta.status_code == 201
    return respuesta.json()


@pytest.fixture
def partido(cliente: TestClient) -> dict:
    respuesta = cliente.post("/partidos", json=datos_partido())
    assert respuesta.status_code == 201
    return respuesta.json()
