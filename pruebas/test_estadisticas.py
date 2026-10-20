"""Pruebas del módulo Estadísticas de partidos."""

import pytest

from pruebas.datos_prueba import datos_estadistica, datos_jugador


def test_registrar_estadistica(cliente, jugador, partido):
    respuesta = cliente.post("/estadisticas", json=datos_estadistica(jugador["id"], partido["id"]))
    assert respuesta.status_code == 201
    assert respuesta.json()["goles"] == 1


def test_estadistica_con_jugador_o_partido_inexistente(cliente, jugador, partido):
    sin_jugador = cliente.post("/estadisticas", json=datos_estadistica(999, partido["id"]))
    sin_partido = cliente.post("/estadisticas", json=datos_estadistica(jugador["id"], 999))
    assert sin_jugador.status_code == 404
    assert sin_partido.status_code == 404


def test_no_se_permite_estadistica_duplicada_para_jugador_y_partido(cliente, jugador, partido):
    cuerpo = datos_estadistica(jugador["id"], partido["id"])
    assert cliente.post("/estadisticas", json=cuerpo).status_code == 201
    assert cliente.post("/estadisticas", json=cuerpo).status_code == 409


def test_los_goles_de_jugadores_no_pueden_superar_el_marcador(cliente, jugador, partido):
    # El partido terminó 2-1: un jugador no puede anotar 3 goles.
    respuesta = cliente.post(
        "/estadisticas",
        json=datos_estadistica(jugador["id"], partido["id"], goles=3, remates=5),
    )
    assert respuesta.status_code == 409
    assert "superarían" in respuesta.json()["detalle"]


def test_suma_de_goles_entre_varios_jugadores(cliente, jugador, partido):
    otro = cliente.post(
        "/jugadores", json=datos_jugador(nombre_completo="Luis Rojas Pérez", numero_camiseta=7)
    ).json()
    assert cliente.post(
        "/estadisticas", json=datos_estadistica(jugador["id"], partido["id"], goles=2, remates=4)
    ).status_code == 201
    # Ya se asignaron los 2 goles del partido; otro gol adicional es inválido.
    respuesta = cliente.post("/estadisticas", json=datos_estadistica(otro["id"], partido["id"]))
    assert respuesta.status_code == 409


@pytest.mark.parametrize(
    "cambios, campo",
    [
        ({"minutos_jugados": 200}, "minutos_jugados"),
        ({"minutos_jugados": -1}, "minutos_jugados"),
        ({"tarjetas_amarillas": 3}, "tarjetas_amarillas"),
        ({"tarjetas_rojas": 2}, "tarjetas_rojas"),
        ({"goles": -1}, "goles"),
    ],
)
def test_estadistica_con_rangos_invalidos(cliente, jugador, partido, cambios, campo):
    cuerpo = datos_estadistica(jugador["id"], partido["id"], **cambios)
    respuesta = cliente.post("/estadisticas", json=cuerpo)
    assert respuesta.status_code == 422
    assert campo in [e["campo"] for e in respuesta.json()["errores"]]


def test_remates_no_pueden_ser_menores_que_goles(cliente, jugador, partido):
    cuerpo = datos_estadistica(jugador["id"], partido["id"], goles=1, remates=0)
    respuesta = cliente.post("/estadisticas", json=cuerpo)
    assert respuesta.status_code == 422
    assert "remates" in respuesta.json()["errores"][0]["mensaje"].lower()


def test_jugador_sin_minutos_no_puede_tener_acciones(cliente, jugador, partido):
    cuerpo = datos_estadistica(jugador["id"], partido["id"], minutos_jugados=0)
    assert cliente.post("/estadisticas", json=cuerpo).status_code == 422


def test_actualizar_y_eliminar_estadistica(cliente, jugador, partido):
    estadistica = cliente.post(
        "/estadisticas", json=datos_estadistica(jugador["id"], partido["id"])
    ).json()

    cuerpo = datos_estadistica(jugador["id"], partido["id"], minutos_jugados=60)
    actualizada = cliente.put(f"/estadisticas/{estadistica['id']}", json=cuerpo)
    assert actualizada.status_code == 200
    assert actualizada.json()["minutos_jugados"] == 60

    assert cliente.delete(f"/estadisticas/{estadistica['id']}").status_code == 204
    assert cliente.get(f"/estadisticas/{estadistica['id']}").status_code == 404
