
import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from app.seguridad import instalar_seguridad


@pytest.fixture
def cliente_seguro(monkeypatch):
    monkeypatch.setenv("APP_USERNAME", "admin")
    monkeypatch.setenv("APP_PASSWORD", "clave-ficticia-de-prueba")

    app = FastAPI()
    app.state.forzar_csv = False
    instalar_seguridad(app)

    @app.get("/salud")
    def salud():
        return {"estado": "ok"}

    @app.get("/web")
    def web():
        return {"acceso": "autorizado"}

    @app.post("/jugadores")
    def jugadores():
        return {"resultado": "ok"}

    with TestClient(app) as cliente:
        yield cliente


def test_acceso_sin_credenciales(cliente_seguro):
    respuesta = cliente_seguro.get("/web")
    assert respuesta.status_code == 401
    assert "WWW-Authenticate" in respuesta.headers


def test_password_incorrecta(cliente_seguro):
    respuesta = cliente_seguro.get(
        "/web", auth=("admin", "incorrecta")
    )
    assert respuesta.status_code == 401


def test_usuario_incorrecto(cliente_seguro):
    respuesta = cliente_seguro.get(
        "/web", auth=("otro", "clave-ficticia-de-prueba")
    )
    assert respuesta.status_code == 401


def test_acceso_autorizado(cliente_seguro):
    respuesta = cliente_seguro.get(
        "/web", auth=("admin", "clave-ficticia-de-prueba")
    )
    assert respuesta.status_code == 200


def test_salud_publica(cliente_seguro):
    assert cliente_seguro.get("/salud").status_code == 200


def test_escritura_sin_autenticacion(cliente_seguro):
    assert cliente_seguro.post("/jugadores").status_code == 401


def test_token_invalido(cliente_seguro):
    respuesta = cliente_seguro.get(
        "/web", headers={"Authorization": "Basic !!!"}
    )
    assert respuesta.status_code == 401


def test_password_no_configurada(cliente_seguro, monkeypatch):
    monkeypatch.setenv("APP_PASSWORD", "")
    assert cliente_seguro.get("/web").status_code == 503
