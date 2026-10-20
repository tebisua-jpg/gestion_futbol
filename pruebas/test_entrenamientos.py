"""Pruebas del módulo Entrenamientos."""

import pytest

from pruebas.datos_prueba import datos_asistencia, datos_entrenamiento


def test_crud_completo_de_entrenamientos(cliente):
    # Crear
    creado = cliente.post("/entrenamientos", json=datos_entrenamiento())
    assert creado.status_code == 201
    entrenamiento_id = creado.json()["id"]

    # Listar y obtener por id
    assert len(cliente.get("/entrenamientos").json()) == 1
    assert cliente.get(f"/entrenamientos/{entrenamiento_id}").json()["duracion_minutos"] == 90

    # Actualizar
    actualizado = cliente.put(
        f"/entrenamientos/{entrenamiento_id}",
        json=datos_entrenamiento(tipo_entrenamiento="tactico", duracion_minutos=60),
    )
    assert actualizado.status_code == 200
    assert actualizado.json()["tipo_entrenamiento"] == "tactico"

    # Eliminar
    assert cliente.delete(f"/entrenamientos/{entrenamiento_id}").status_code == 204
    assert cliente.get(f"/entrenamientos/{entrenamiento_id}").status_code == 404


@pytest.mark.parametrize(
    "cambios, campo",
    [
        ({"duracion_minutos": 5}, "duracion_minutos"),
        ({"duracion_minutos": 500}, "duracion_minutos"),
        ({"tipo_entrenamiento": "yoga"}, "tipo_entrenamiento"),
        ({"fecha": "05/10/2026"}, "fecha"),
        ({"descripcion": "ok"}, "descripcion"),
    ],
)
def test_entrenamiento_con_datos_invalidos(cliente, cambios, campo):
    respuesta = cliente.post("/entrenamientos", json=datos_entrenamiento(**cambios))
    assert respuesta.status_code == 422
    assert campo in [e["campo"] for e in respuesta.json()["errores"]]


def test_no_se_puede_eliminar_entrenamiento_con_asistencias(cliente, jugador, entrenamiento):
    cliente.post("/asistencias", json=datos_asistencia(jugador["id"], entrenamiento["id"]))
    respuesta = cliente.delete(f"/entrenamientos/{entrenamiento['id']}")
    assert respuesta.status_code == 409


def test_actualizar_entrenamiento_inexistente_devuelve_404(cliente):
    respuesta = cliente.put("/entrenamientos/77", json=datos_entrenamiento())
    assert respuesta.status_code == 404
