"""Pruebas de los reportes de jugador y de equipo."""

import pytest

from pruebas.datos_prueba import (
    datos_asistencia,
    datos_entrenamiento,
    datos_estadistica,
    datos_jugador,
    datos_partido,
)


@pytest.fixture
def escenario(cliente):
    """Dos jugadores, dos entrenamientos y dos partidos con estadísticas conocidas.

    Jugador 1: 2 partidos (90 y 60 min), 3 goles, 1 asistencia, asistió a 2/2 entrenamientos.
    Jugador 2: sin partidos, asistió a 1/2 entrenamientos.
    """
    j1 = cliente.post("/jugadores", json=datos_jugador()).json()
    j2 = cliente.post(
        "/jugadores",
        json=datos_jugador(nombre_completo="Luis Fernando Rojas", numero_camiseta=4, posicion="defensa"),
    ).json()
    e1 = cliente.post("/entrenamientos", json=datos_entrenamiento()).json()
    e2 = cliente.post("/entrenamientos", json=datos_entrenamiento(fecha="2026-10-07")).json()
    p1 = cliente.post("/partidos", json=datos_partido(goles_favor=3, goles_contra=1)).json()
    p2 = cliente.post("/partidos", json=datos_partido(rival="Nacional", goles_favor=1, goles_contra=1)).json()

    for jugador_id, entrenamiento_id, asistio in [
        (j1["id"], e1["id"], True),
        (j1["id"], e2["id"], True),
        (j2["id"], e1["id"], True),
        (j2["id"], e2["id"], False),
    ]:
        assert cliente.post("/asistencias", json=datos_asistencia(jugador_id, entrenamiento_id, asistio)).status_code == 201

    estadisticas = [
        datos_estadistica(j1["id"], p1["id"], minutos_jugados=90, goles=2, asistencias=1, remates=4),
        datos_estadistica(j1["id"], p2["id"], minutos_jugados=60, goles=1, asistencias=0, remates=2),
    ]
    for cuerpo in estadisticas:
        assert cliente.post("/estadisticas", json=cuerpo).status_code == 201

    return {"j1": j1, "j2": j2}


def test_reporte_de_jugador(cliente, escenario):
    respuesta = cliente.get(f"/reportes/jugador/{escenario['j1']['id']}")
    assert respuesta.status_code == 200
    reporte = respuesta.json()
    assert reporte["nombre_completo"] == "Andrés Felipe Castro"
    assert reporte["partidos_jugados"] == 2
    assert reporte["goles"] == 3
    assert reporte["asistencias"] == 1
    assert reporte["promedio_minutos"] == 75.0
    assert reporte["porcentaje_asistencia"] == 100.0


def test_reporte_de_jugador_sin_partidos_y_con_asistencia_parcial(cliente, escenario):
    reporte = cliente.get(f"/reportes/jugador/{escenario['j2']['id']}").json()
    assert reporte["partidos_jugados"] == 0
    assert reporte["goles"] == 0
    assert reporte["promedio_minutos"] == 0.0
    assert reporte["porcentaje_asistencia"] == 50.0


def test_reporte_de_jugador_inexistente_devuelve_404(cliente):
    assert cliente.get("/reportes/jugador/999").status_code == 404


def test_reporte_de_jugador_sin_ningun_registro_devuelve_ceros(cliente, jugador):
    reporte = cliente.get(f"/reportes/jugador/{jugador['id']}").json()
    assert reporte["partidos_jugados"] == 0
    assert reporte["porcentaje_asistencia"] == 0.0


def test_reporte_del_equipo(cliente, escenario):
    respuesta = cliente.get("/reportes/equipo")
    assert respuesta.status_code == 200
    reporte = respuesta.json()
    assert reporte["cantidad_jugadores"] == 2
    assert reporte["total_partidos"] == 2
    assert reporte["goles_totales"] == 4
    assert reporte["goles_contra_totales"] == 2
    assert reporte["asistencias_totales"] == 1
    # (100 % del jugador 1 + 50 % del jugador 2) / 2
    assert reporte["porcentaje_asistencia_promedio"] == 75.0


def test_reporte_del_equipo_vacio(cliente):
    respuesta = cliente.get("/reportes/equipo")
    assert respuesta.status_code == 200
    assert respuesta.json() == {
        "cantidad_jugadores": 0,
        "total_partidos": 0,
        "goles_totales": 0,
        "goles_contra_totales": 0,
        "asistencias_totales": 0,
        "porcentaje_asistencia_promedio": 0.0,
        "jugadores_activos": 0,
        "jugadores_inactivos": 0,
        "total_entrenamientos": 0,
        "partidos_ganados": 0,
        "partidos_empatados": 0,
        "partidos_perdidos": 0,
        "diferencia_goles": 0,
        "porcentaje_victorias": 0.0,
    }


