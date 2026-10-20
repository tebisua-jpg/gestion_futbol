"""Carga datos de ejemplo en los CSV para probar la API rápidamente.

Uso (desde la raíz del proyecto):
    python scripts/cargar_datos_ejemplo.py

Solo carga datos si todavía no hay jugadores registrados.
"""

import sys
from datetime import date
from pathlib import Path

# Permite ejecutar el script directamente desde PyCharm o la terminal.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.config import obtener_directorio_datos  # noqa: E402
from app.esquemas.asistencia import AsistenciaBase  # noqa: E402
from app.esquemas.entrenamiento import EntrenamientoBase  # noqa: E402
from app.esquemas.estadistica import EstadisticaBase  # noqa: E402
from app.esquemas.jugador import JugadorBase  # noqa: E402
from app.esquemas.partido import PartidoBase  # noqa: E402
from app.repositorios.almacen import Almacen  # noqa: E402
from app.servicios.asistencias import ServicioAsistencias  # noqa: E402
from app.servicios.entrenamientos import ServicioEntrenamientos  # noqa: E402
from app.servicios.estadisticas import ServicioEstadisticas  # noqa: E402
from app.servicios.jugadores import ServicioJugadores  # noqa: E402
from app.servicios.partidos import ServicioPartidos  # noqa: E402

JUGADORES = [
    ("Carlos Andrés Gómez", 28, "portero", 1, 1.88, 82.0),
    ("Luis Fernando Rojas", 25, "defensa", 4, 1.82, 78.0),
    ("Miguel Ángel Torres", 23, "defensa", 3, 1.78, 72.0),
    ("Juan David Herrera", 26, "mediocampista", 8, 1.75, 70.0),
    ("Santiago Vélez", 22, "mediocampista", 10, 1.72, 68.0),
    ("Andrés Felipe Castro", 24, "delantero", 9, 1.80, 75.0),
]

ENTRENAMIENTOS = [
    (date(2026, 10, 5), "fisico", 90, "Resistencia aeróbica y trabajo de fuerza."),
    (date(2026, 10, 7), "tactico", 75, "Salida de balón y presión alta."),
    (date(2026, 10, 9), "tecnico", 60, "Pases, control y definición."),
]

PARTIDOS = [
    ("Millonarios", "Liga BetPlay", date(2026, 9, 20), 2, 1),
    ("Deportivo Cali", "Liga BetPlay", date(2026, 10, 4), 1, 1),
    ("Atlético Nacional", "Copa Colombia", date(2026, 10, 11), 3, 0),
]

# (jugador_id, partido_id, minutos, goles, asistencias, remates, pases, amarillas, rojas)
ESTADISTICAS = [
    (2, 1, 90, 0, 0, 1, 40, 0, 0),
    (4, 1, 90, 0, 1, 2, 55, 0, 0),
    (5, 1, 80, 1, 0, 3, 48, 1, 0),
    (6, 1, 90, 1, 0, 4, 20, 0, 0),
    (4, 2, 90, 0, 0, 1, 60, 0, 0),
    (5, 2, 75, 1, 0, 2, 44, 0, 0),
    (6, 2, 85, 0, 1, 3, 18, 1, 0),
    (3, 3, 90, 0, 0, 0, 50, 0, 0),
    (5, 3, 90, 1, 1, 2, 52, 0, 0),
    (6, 3, 70, 2, 0, 5, 15, 0, 0),
]


def cargar() -> None:
    almacen = Almacen(obtener_directorio_datos())
    if almacen.jugadores.listar():
        print("Ya existen jugadores registrados: no se cargaron datos de ejemplo.")
        return

    jugadores = ServicioJugadores(almacen)
    entrenamientos = ServicioEntrenamientos(almacen)
    asistencias = ServicioAsistencias(almacen)
    partidos = ServicioPartidos(almacen)
    estadisticas = ServicioEstadisticas(almacen)

    for nombre, edad, posicion, camiseta, estatura, peso in JUGADORES:
        jugadores.crear(
            JugadorBase(
                nombre_completo=nombre,
                edad=edad,
                posicion=posicion,
                numero_camiseta=camiseta,
                estatura=estatura,
                peso=peso,
            )
        )

    for fecha, tipo, duracion, descripcion in ENTRENAMIENTOS:
        entrenamientos.crear(
            EntrenamientoBase(
                fecha=fecha,
                tipo_entrenamiento=tipo,
                duracion_minutos=duracion,
                descripcion=descripcion,
            )
        )

    for jugador_id in range(1, len(JUGADORES) + 1):
        for entrenamiento_id in range(1, len(ENTRENAMIENTOS) + 1):
            asistencias.crear(
                AsistenciaBase(
                    jugador_id=jugador_id,
                    entrenamiento_id=entrenamiento_id,
                    asistio=(jugador_id + entrenamiento_id) % 5 != 0,
                )
            )

    for rival, competencia, fecha, favor, contra in PARTIDOS:
        partidos.crear(
            PartidoBase(
                rival=rival,
                competencia=competencia,
                fecha=fecha,
                goles_favor=favor,
                goles_contra=contra,
            )
        )

    for jid, pid, minutos, goles, asist, remates, pases, amarillas, rojas in ESTADISTICAS:
        estadisticas.crear(
            EstadisticaBase(
                jugador_id=jid,
                partido_id=pid,
                minutos_jugados=minutos,
                goles=goles,
                asistencias=asist,
                remates=remates,
                pases_completados=pases,
                tarjetas_amarillas=amarillas,
                tarjetas_rojas=rojas,
            )
        )

    print(f"Datos de ejemplo cargados en: {almacen.directorio}")


if __name__ == "__main__":
    cargar()
