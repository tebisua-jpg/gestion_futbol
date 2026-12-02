
"""Pruebas de integracion del repositorio SQL con almacenamiento aislado."""

import pytest

from sqlalchemy import event
from sqlmodel import SQLModel, create_engine

from app.excepciones import ConflictoError
from data.db.operations.almacen import AlmacenDB

from models.jugador import JugadorBase
from models.entrenamiento import EntrenamientoBase
from models.partido import PartidoBase
from models.asistencia import AsistenciaBase
from models.estadistica import EstadisticaBase

from pruebas.datos_prueba import (
    datos_jugador,
    datos_entrenamiento,
    datos_partido,
)


@pytest.fixture
def motor_sql(tmp_path):
    ruta = tmp_path / "pruebas_sql.db"

    motor = create_engine(
        f"sqlite:///{ruta.as_posix()}",
        connect_args={"check_same_thread": False},
    )

    @event.listens_for(motor, "connect")
    def activar_claves_foraneas(connection, _):
        connection.execute("PRAGMA foreign_keys=ON")

    SQLModel.metadata.create_all(motor)

    try:
        yield motor
    finally:
        motor.dispose()


@pytest.fixture
def almacen_sql(motor_sql):
    return AlmacenDB(motor_sql)


@pytest.fixture
def jugador_sql(almacen_sql):
    return almacen_sql.jugadores.crear(
        JugadorBase(**datos_jugador())
    )


@pytest.fixture
def entrenamiento_sql(almacen_sql):
    return almacen_sql.entrenamientos.crear(
        EntrenamientoBase(**datos_entrenamiento())
    )


@pytest.fixture
def partido_sql(almacen_sql):
    return almacen_sql.partidos.crear(
        PartidoBase(**datos_partido())
    )


def crear_estadistica(jugador_id, partido_id):
    return EstadisticaBase(
        jugador_id=jugador_id,
        partido_id=partido_id,
        minutos_jugados=90,
        goles=1,
        asistencias=1,
        remates=3,
        pases_completados=20,
        tarjetas_amarillas=0,
        tarjetas_rojas=0,
    )


def test_sql_crear_jugador(almacen_sql, jugador_sql):
    assert jugador_sql.id is not None
    assert almacen_sql.jugadores.obtener(
        jugador_sql.id
    ) == jugador_sql


def test_sql_listar_jugadores(almacen_sql, jugador_sql):
    registros = almacen_sql.jugadores.listar()
    assert len(registros) == 1
    assert registros[0].id == jugador_sql.id


def test_sql_actualizar_jugador(almacen_sql, jugador_sql):
    datos = JugadorBase(**datos_jugador(edad=30))

    actualizado = almacen_sql.jugadores.actualizar(
        jugador_sql.id, datos
    )

    assert actualizado.edad == 30
    assert almacen_sql.jugadores.obtener(
        jugador_sql.id
    ).edad == 30


def test_sql_eliminar_jugador(almacen_sql, jugador_sql):
    assert almacen_sql.jugadores.eliminar(
        jugador_sql.id
    ) is True

    assert almacen_sql.jugadores.obtener(
        jugador_sql.id
    ) is None


def test_sql_registro_inexistente(almacen_sql):
    assert almacen_sql.jugadores.obtener(9999) is None

    assert almacen_sql.jugadores.actualizar(
        9999, JugadorBase(**datos_jugador())
    ) is None

    assert almacen_sql.jugadores.eliminar(9999) is False


def test_sql_camiseta_duplicada(almacen_sql, jugador_sql):
    datos = JugadorBase(**datos_jugador(
        nombre_completo="Pedro Gomez Ruiz"
    ))

    with pytest.raises(ConflictoError):
        almacen_sql.jugadores.crear(datos)

    assert len(almacen_sql.jugadores.listar()) == 1


def test_sql_crear_entrenamiento(
    almacen_sql, entrenamiento_sql
):
    assert almacen_sql.entrenamientos.obtener(
        entrenamiento_sql.id
    ) == entrenamiento_sql


def test_sql_crear_partido(almacen_sql, partido_sql):
    assert almacen_sql.partidos.obtener(
        partido_sql.id
    ) == partido_sql


def test_sql_crear_asistencia(
    almacen_sql, jugador_sql, entrenamiento_sql
):
    datos = AsistenciaBase(
        jugador_id=jugador_sql.id,
        entrenamiento_id=entrenamiento_sql.id,
        asistio=True,
    )

    asistencia = almacen_sql.asistencias.crear(datos)

    assert asistencia.asistio is True
    assert asistencia.jugador_id == jugador_sql.id


def test_sql_asistencia_duplicada(
    almacen_sql, jugador_sql, entrenamiento_sql
):
    datos = AsistenciaBase(
        jugador_id=jugador_sql.id,
        entrenamiento_id=entrenamiento_sql.id,
        asistio=True,
    )

    almacen_sql.asistencias.crear(datos)

    with pytest.raises(ConflictoError):
        almacen_sql.asistencias.crear(datos)

    assert len(almacen_sql.asistencias.listar()) == 1


def test_sql_estadistica_duplicada(
    almacen_sql, jugador_sql, partido_sql
):
    datos = crear_estadistica(
        jugador_sql.id, partido_sql.id
    )

    registro = almacen_sql.estadisticas.crear(datos)

    assert registro.goles == 1

    with pytest.raises(ConflictoError):
        almacen_sql.estadisticas.crear(datos)

    assert len(almacen_sql.estadisticas.listar()) == 1


def test_sql_integridad_referencial(
    almacen_sql, entrenamiento_sql
):
    datos = AsistenciaBase(
        jugador_id=9999,
        entrenamiento_id=entrenamiento_sql.id,
        asistio=True,
    )

    with pytest.raises(ConflictoError):
        almacen_sql.asistencias.crear(datos)

    assert almacen_sql.asistencias.listar() == []
