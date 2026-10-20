"""Pruebas del módulo Jugadores."""

import pytest

from pruebas.datos_prueba import datos_asistencia, datos_entrenamiento, datos_jugador


def test_crear_jugador_devuelve_201_y_asigna_id(cliente):
    respuesta = cliente.post("/jugadores", json=datos_jugador())
    assert respuesta.status_code == 201
    cuerpo = respuesta.json()
    assert cuerpo["id"] == 1
    assert cuerpo["nombre_completo"] == "Andrés Felipe Castro"
    assert cuerpo["estado"] == "activo"


def test_listar_jugadores_y_filtrar_por_posicion(cliente):
    cliente.post("/jugadores", json=datos_jugador())
    cliente.post(
        "/jugadores",
        json=datos_jugador(nombre_completo="Carlos Gómez", posicion="portero", numero_camiseta=1),
    )

    todos = cliente.get("/jugadores").json()
    porteros = cliente.get("/jugadores", params={"posicion": "portero"}).json()

    assert len(todos) == 2
    assert [j["nombre_completo"] for j in porteros] == ["Carlos Gómez"]


def test_obtener_jugador_por_id(cliente, jugador):
    respuesta = cliente.get(f"/jugadores/{jugador['id']}")
    assert respuesta.status_code == 200
    assert respuesta.json() == jugador


def test_obtener_jugador_inexistente_devuelve_404_en_espanol(cliente):
    respuesta = cliente.get("/jugadores/999")
    assert respuesta.status_code == 404
    assert respuesta.json()["detalle"] == "No se encontró el jugador con id 999."


def test_actualizar_jugador(cliente, jugador):
    nuevos = datos_jugador(edad=25, estado="lesionado")
    respuesta = cliente.put(f"/jugadores/{jugador['id']}", json=nuevos)
    assert respuesta.status_code == 200
    assert respuesta.json()["edad"] == 25
    assert cliente.get(f"/jugadores/{jugador['id']}").json()["estado"] == "lesionado"


def test_eliminar_jugador(cliente, jugador):
    assert cliente.delete(f"/jugadores/{jugador['id']}").status_code == 204
    assert cliente.get(f"/jugadores/{jugador['id']}").status_code == 404


def test_numero_de_camiseta_duplicado_devuelve_409(cliente, jugador):
    respuesta = cliente.post(
        "/jugadores", json=datos_jugador(nombre_completo="Luis Rojas Pérez")
    )
    assert respuesta.status_code == 409
    assert "camiseta" in respuesta.json()["detalle"]


def test_un_jugador_puede_conservar_su_camiseta_al_actualizarse(cliente, jugador):
    respuesta = cliente.put(f"/jugadores/{jugador['id']}", json=datos_jugador(peso=77))
    assert respuesta.status_code == 200


@pytest.mark.parametrize(
    "cambios, campo",
    [
        ({"edad": 10}, "edad"),
        ({"edad": 70}, "edad"),
        ({"numero_camiseta": 0}, "numero_camiseta"),
        ({"numero_camiseta": 100}, "numero_camiseta"),
        ({"estatura": 3.5}, "estatura"),
        ({"peso": 10}, "peso"),
        ({"posicion": "arquero"}, "posicion"),
        ({"estado": "desconocido"}, "estado"),
        ({"nombre_completo": "Pelé"}, "nombre_completo"),
        ({"nombre_completo": "Juan 123 Pérez"}, "nombre_completo"),
        ({"foto": "archivo.pdf"}, "foto"),
    ],
)
def test_datos_invalidos_devuelven_422_con_mensaje_en_espanol(cliente, cambios, campo):
    respuesta = cliente.post("/jugadores", json=datos_jugador(**cambios))
    assert respuesta.status_code == 422
    errores = respuesta.json()["errores"]
    assert campo in [e["campo"] for e in errores]


def test_faltan_campos_obligatorios(cliente):
    respuesta = cliente.post("/jugadores", json={"nombre_completo": "Juan Pérez"})
    assert respuesta.status_code == 422
    mensajes = {e["campo"]: e["mensaje"] for e in respuesta.json()["errores"]}
    assert mensajes["edad"] == "Este campo es obligatorio."


def test_la_foto_es_opcional(cliente):
    datos = datos_jugador()
    del datos["foto"]
    respuesta = cliente.post("/jugadores", json=datos)
    assert respuesta.status_code == 201
    assert respuesta.json()["foto"] is None


def test_no_se_puede_eliminar_jugador_con_asistencias(cliente, jugador):
    entrenamiento = cliente.post("/entrenamientos", json=datos_entrenamiento()).json()
    cliente.post("/asistencias", json=datos_asistencia(jugador["id"], entrenamiento["id"]))

    respuesta = cliente.delete(f"/jugadores/{jugador['id']}")
    assert respuesta.status_code == 409
