"""Pruebas del módulo Asistencias."""

from pruebas.datos_prueba import datos_asistencia


def test_registrar_asistencia(cliente, jugador, entrenamiento):
    respuesta = cliente.post(
        "/asistencias", json=datos_asistencia(jugador["id"], entrenamiento["id"], True)
    )
    assert respuesta.status_code == 201
    assert respuesta.json()["asistio"] is True


def test_asistencia_con_jugador_inexistente_devuelve_404(cliente, entrenamiento):
    respuesta = cliente.post("/asistencias", json=datos_asistencia(999, entrenamiento["id"]))
    assert respuesta.status_code == 404
    assert "jugador" in respuesta.json()["detalle"]


def test_asistencia_con_entrenamiento_inexistente_devuelve_404(cliente, jugador):
    respuesta = cliente.post("/asistencias", json=datos_asistencia(jugador["id"], 999))
    assert respuesta.status_code == 404
    assert "entrenamiento" in respuesta.json()["detalle"]


def test_no_se_permite_asistencia_duplicada(cliente, jugador, entrenamiento):
    cuerpo = datos_asistencia(jugador["id"], entrenamiento["id"])
    assert cliente.post("/asistencias", json=cuerpo).status_code == 201
    assert cliente.post("/asistencias", json=cuerpo).status_code == 409


def test_actualizar_y_eliminar_asistencia(cliente, jugador, entrenamiento):
    asistencia = cliente.post(
        "/asistencias", json=datos_asistencia(jugador["id"], entrenamiento["id"], True)
    ).json()

    actualizada = cliente.put(
        f"/asistencias/{asistencia['id']}",
        json=datos_asistencia(jugador["id"], entrenamiento["id"], False),
    )
    assert actualizada.status_code == 200
    assert actualizada.json()["asistio"] is False

    assert cliente.delete(f"/asistencias/{asistencia['id']}").status_code == 204
    assert cliente.get(f"/asistencias/{asistencia['id']}").status_code == 404


def test_filtrar_asistencias_por_jugador(cliente, jugador, entrenamiento):
    cliente.post("/asistencias", json=datos_asistencia(jugador["id"], entrenamiento["id"]))
    assert len(cliente.get("/asistencias", params={"jugador_id": jugador["id"]}).json()) == 1
    assert cliente.get("/asistencias", params={"jugador_id": 999}).json() == []


def test_asistio_debe_ser_booleano(cliente, jugador, entrenamiento):
    cuerpo = datos_asistencia(jugador["id"], entrenamiento["id"])
    cuerpo["asistio"] = "quizas"
    respuesta = cliente.post("/asistencias", json=cuerpo)
    assert respuesta.status_code == 422
    assert "asistio" in [e["campo"] for e in respuesta.json()["errores"]]
