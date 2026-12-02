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


def test_eliminar_jugador_es_baja_logica_y_conserva_el_registro(cliente, jugador):
    respuesta = cliente.delete(f"/jugadores/{jugador['id']}")
    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "inactivo"
    # El registro sigue existiendo (histórico).
    consulta = cliente.get(f"/jugadores/{jugador['id']}")
    assert consulta.status_code == 200
    assert consulta.json()["estado"] == "inactivo"


def test_los_inactivos_se_pueden_listar_y_filtrar(cliente, jugador):
    cliente.post(
        "/jugadores", json=datos_jugador(nombre_completo="Luis Rojas Pérez", numero_camiseta=4)
    )
    cliente.delete(f"/jugadores/{jugador['id']}")

    activos = cliente.get("/jugadores", params={"estado": "activo"}).json()
    inactivos = cliente.get("/jugadores", params={"estado": "inactivo"}).json()
    assert [j["nombre_completo"] for j in activos] == ["Luis Rojas Pérez"]
    assert [j["id"] for j in inactivos] == [jugador["id"]]


def test_dar_de_baja_dos_veces_no_falla(cliente, jugador):
    assert cliente.delete(f"/jugadores/{jugador['id']}").status_code == 200
    assert cliente.delete(f"/jugadores/{jugador['id']}").status_code == 200


def test_un_jugador_dado_de_baja_libera_su_camiseta(cliente, jugador):
    cliente.delete(f"/jugadores/{jugador['id']}")
    nuevo = cliente.post("/jugadores", json=datos_jugador(nombre_completo="Pedro Gómez Ruiz"))
    assert nuevo.status_code == 201


def test_no_se_puede_reactivar_si_la_camiseta_fue_tomada(cliente, jugador):
    cliente.delete(f"/jugadores/{jugador['id']}")
    cliente.post("/jugadores", json=datos_jugador(nombre_completo="Pedro Gómez Ruiz"))
    reactivar = cliente.put(f"/jugadores/{jugador['id']}", json=datos_jugador(estado="activo"))
    assert reactivar.status_code == 409


def test_eliminacion_permanente_de_jugador_sin_historial(cliente, jugador):
    respuesta = cliente.delete(f"/jugadores/{jugador['id']}", params={"permanente": True})
    assert respuesta.status_code == 200
    assert cliente.get(f"/jugadores/{jugador['id']}").status_code == 404


def test_baja_de_jugador_inexistente_devuelve_404(cliente):
    assert cliente.delete("/jugadores/999").status_code == 404


def test_buscar_jugador_por_nombre_sin_distinguir_tildes_ni_mayusculas(cliente, jugador):
    cliente.post(
        "/jugadores", json=datos_jugador(nombre_completo="Luis Rojas Pérez", numero_camiseta=4)
    )
    respuesta = cliente.get("/jugadores/buscar", params={"nombre": "ANDRES"})
    assert respuesta.status_code == 200
    assert [j["nombre_completo"] for j in respuesta.json()] == ["Andrés Felipe Castro"]
    assert len(cliente.get("/jugadores/buscar", params={"nombre": "perez"}).json()) == 1


def test_buscar_jugador_por_numero_de_camiseta(cliente, jugador):
    resultado = cliente.get("/jugadores/buscar", params={"numero_camiseta": 9}).json()
    assert [j["id"] for j in resultado] == [jugador["id"]]
    assert cliente.get("/jugadores/buscar", params={"numero_camiseta": 10}).json() == []


def test_buscar_sin_criterios_devuelve_400_en_espanol(cliente):
    respuesta = cliente.get("/jugadores/buscar")
    assert respuesta.status_code == 400
    assert "criterio" in respuesta.json()["detalle"]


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


def test_eliminacion_permanente_bloqueada_si_tiene_asistencias(cliente, jugador):
    entrenamiento = cliente.post("/entrenamientos", json=datos_entrenamiento()).json()
    cliente.post("/asistencias", json=datos_asistencia(jugador["id"], entrenamiento["id"]))

    respuesta = cliente.delete(f"/jugadores/{jugador['id']}", params={"permanente": True})
    assert respuesta.status_code == 409
    # La baja lógica sí está permitida y conserva el histórico.
    assert cliente.delete(f"/jugadores/{jugador['id']}").status_code == 200
