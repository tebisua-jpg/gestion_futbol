"""Pruebas de la persistencia en CSV y de la configuración general."""

import csv

from fastapi.testclient import TestClient

from app.esquemas.jugador import Jugador, JugadorBase
from app.main import crear_app
from app.repositorios.repositorio_csv import RepositorioCSV
from pruebas.datos_prueba import datos_jugador

ARCHIVOS = [
    "jugadores.csv",
    "entrenamientos.csv",
    "asistencias.csv",
    "partidos.csv",
    "estadisticas.csv",
]


def test_los_csv_se_crean_automaticamente_al_iniciar(directorio_datos):
    assert not directorio_datos.exists()
    with TestClient(crear_app(directorio_datos)):
        for nombre in ARCHIVOS:
            assert (directorio_datos / nombre).is_file(), f"Falta {nombre}"


def test_los_csv_nuevos_solo_tienen_encabezados(cliente, directorio_datos):
    with (directorio_datos / "jugadores.csv").open(encoding="utf-8") as archivo:
        filas = list(csv.reader(archivo))
    assert filas == [
        [
            "id",
            "nombre_completo",
            "edad",
            "posicion",
            "numero_camiseta",
            "estatura",
            "peso",
            "foto",
            "estado",
        ]
    ]


def test_los_datos_persisten_al_reiniciar_la_aplicacion(directorio_datos):
    with TestClient(crear_app(directorio_datos)) as primera:
        primera.post("/jugadores", json=datos_jugador())

    with TestClient(crear_app(directorio_datos)) as segunda:
        jugadores = segunda.get("/jugadores").json()
        assert len(jugadores) == 1
        assert jugadores[0]["nombre_completo"] == "Andrés Felipe Castro"


def test_el_archivo_csv_contiene_el_registro_guardado(cliente, directorio_datos):
    cliente.post("/jugadores", json=datos_jugador())
    with (directorio_datos / "jugadores.csv").open(encoding="utf-8", newline="") as archivo:
        filas = list(csv.DictReader(archivo))
    assert len(filas) == 1
    assert filas[0]["nombre_completo"] == "Andrés Felipe Castro"
    assert filas[0]["numero_camiseta"] == "9"


def test_los_ids_no_se_reutilizan_tras_eliminar_el_ultimo_registro_intermedio(cliente):
    primero = cliente.post("/jugadores", json=datos_jugador()).json()
    segundo = cliente.post("/jugadores", json=datos_jugador(nombre_completo="Luis Rojas Pérez", numero_camiseta=4)).json()
    cliente.delete(f"/jugadores/{primero['id']}")
    tercero = cliente.post("/jugadores", json=datos_jugador(nombre_completo="Pedro Gómez Ruiz", numero_camiseta=5)).json()
    assert (primero["id"], segundo["id"], tercero["id"]) == (1, 2, 3)


def test_repositorio_csv_crud_directo(tmp_path):
    repositorio = RepositorioCSV(tmp_path / "jugadores.csv", Jugador)

    creado = repositorio.crear(JugadorBase(**datos_jugador()))
    assert creado.id == 1
    assert repositorio.obtener(1) == creado

    cambios = JugadorBase(**datos_jugador(edad=30))
    assert repositorio.actualizar(1, cambios).edad == 30
    assert repositorio.actualizar(99, cambios) is None

    assert repositorio.eliminar(1) is True
    assert repositorio.eliminar(1) is False
    assert repositorio.listar() == []


def test_foto_vacia_se_guarda_y_se_lee_como_none(tmp_path):
    repositorio = RepositorioCSV(tmp_path / "jugadores.csv", Jugador)
    repositorio.crear(JugadorBase(**datos_jugador(foto=None)))
    assert repositorio.listar()[0].foto is None


def test_endpoints_generales_y_documentacion(cliente):
    assert cliente.get("/salud").json() == {"estado": "ok"}
    assert cliente.get("/").json()["documentacion"] == "/docs"
    esquema = cliente.get("/openapi.json").json()
    assert esquema["info"]["title"] == "Gestión de Entrenamientos y Estadísticas de Fútbol"
    assert "/reportes/jugador/{jugador_id}" in esquema["paths"]
    assert "/reportes/equipo" in esquema["paths"]
