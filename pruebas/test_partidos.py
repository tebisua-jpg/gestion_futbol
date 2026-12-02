"""Pruebas del módulo Partidos."""

import pytest

from pruebas.datos_prueba import datos_estadistica, datos_partido


def test_crud_completo_de_partidos(cliente):
    creado = cliente.post("/partidos", json=datos_partido())
    assert creado.status_code == 201
    partido_id = creado.json()["id"]

    assert len(cliente.get("/partidos").json()) == 1
    assert cliente.get(f"/partidos/{partido_id}").json()["rival"] == "Deportivo Cali"

    actualizado = cliente.put(
        f"/partidos/{partido_id}", json=datos_partido(goles_favor=3, goles_contra=0)
    )
    assert actualizado.status_code == 200
    assert actualizado.json()["goles_favor"] == 3

    assert cliente.delete(f"/partidos/{partido_id}").status_code == 204
    assert cliente.get(f"/partidos/{partido_id}").status_code == 404


@pytest.mark.parametrize(
    "cambios, campo",
    [
        ({"goles_favor": -1}, "goles_favor"),
        ({"goles_contra": -3}, "goles_contra"),
        ({"rival": ""}, "rival"),
        ({"fecha": "no-es-fecha"}, "fecha"),
    ],
)
def test_partido_con_datos_invalidos(cliente, cambios, campo):
    respuesta = cliente.post("/partidos", json=datos_partido(**cambios))
    assert respuesta.status_code == 422
    assert campo in [e["campo"] for e in respuesta.json()["errores"]]


def test_no_se_puede_eliminar_partido_con_estadisticas(cliente, jugador, partido):
    cliente.post("/estadisticas", json=datos_estadistica(jugador["id"], partido["id"]))
    assert cliente.delete(f"/partidos/{partido['id']}").status_code == 409


def test_no_se_pueden_bajar_los_goles_por_debajo_de_los_de_los_jugadores(
    cliente, jugador, partido
):
    # El partido (2-1) tiene 1 gol atribuido al jugador.
    cliente.post("/estadisticas", json=datos_estadistica(jugador["id"], partido["id"], goles=2, remates=4))
    respuesta = cliente.put(
        f"/partidos/{partido['id']}", json=datos_partido(goles_favor=1, goles_contra=1)
    )
    assert respuesta.status_code == 409


def test_filtrar_partidos_por_rival_y_competencia(cliente):
    cliente.post("/partidos", json=datos_partido(rival="Deportivo Cali", competencia="Liga BetPlay"))
    cliente.post("/partidos", json=datos_partido(rival="Atlético Nacional", competencia="Copa Colombia"))

    por_rival = cliente.get("/partidos", params={"rival": "atletico"}).json()
    por_competencia = cliente.get("/partidos", params={"competencia": "liga"}).json()
    assert [p["rival"] for p in por_rival] == ["Atlético Nacional"]
    assert [p["rival"] for p in por_competencia] == ["Deportivo Cali"]
    assert len(cliente.get("/partidos").json()) == 2
