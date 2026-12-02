
"""Cálculo de los reportes de jugador y de equipo."""

from collections import defaultdict

from models.reportes import ReporteEquipo, ReporteJugador
from enums.jugador import EstadoJugador
from data.csv.almacen import Almacen
from data.db.operations.almacen import AlmacenDB
from servicios.base import exigir


def _porcentaje(parte: int, total: int) -> float:
    """Calcula un porcentaje redondeado a dos decimales."""
    return round(parte * 100 / total, 2) if total else 0.0


class ServicioReportes:

    def __init__(self, almacen: Almacen | AlmacenDB) -> None:
        self.almacen = almacen

    def reporte_jugador(self, jugador_id: int) -> ReporteJugador:

        jugador = exigir(
            self.almacen.jugadores,
            jugador_id,
            "el jugador"
        )

        estadisticas = [
            e for e in self.almacen.estadisticas.listar()
            if e.jugador_id == jugador_id
        ]

        jugados = [
            e for e in estadisticas
            if e.minutos_jugados > 0
        ]

        promedio = (
            round(
                sum(e.minutos_jugados for e in jugados) / len(jugados),
                2
            )
            if jugados else 0.0
        )

        asistencias = [
            a for a in self.almacen.asistencias.listar()
            if a.jugador_id == jugador_id
        ]

        asistidos = sum(
            1 for a in asistencias if a.asistio
        )

        return ReporteJugador(
            jugador_id=jugador.id,
            nombre_completo=jugador.nombre_completo,
            partidos_jugados=len(jugados),
            goles=sum(e.goles for e in estadisticas),
            asistencias=sum(e.asistencias for e in estadisticas),
            promedio_minutos=promedio,
            porcentaje_asistencia=_porcentaje(
                asistidos, len(asistencias)
            ),
            entrenamientos_registrados=len(asistencias),
            entrenamientos_asistidos=asistidos,
        )

    def reporte_equipo(self) -> ReporteEquipo:

        # Consultar los repositorios.
        jugadores = self.almacen.jugadores.listar()
        partidos = self.almacen.partidos.listar()
        entrenamientos = self.almacen.entrenamientos.listar()
        estadisticas = self.almacen.estadisticas.listar()
        asistencias = self.almacen.asistencias.listar()

        # Estado actual de los jugadores.
        activos = sum(
            1 for j in jugadores
            if j.estado == EstadoJugador.ACTIVO
        )

        inactivos = sum(
            1 for j in jugadores
            if j.estado == EstadoJugador.INACTIVO
        )

        # Resultados deportivos.
        ganados = sum(
            1 for p in partidos
            if p.goles_favor > p.goles_contra
        )

        empatados = sum(
            1 for p in partidos
            if p.goles_favor == p.goles_contra
        )

        perdidos = sum(
            1 for p in partidos
            if p.goles_favor < p.goles_contra
        )

        # Goles del equipo.
        goles_favor = sum(
            p.goles_favor for p in partidos
        )

        goles_contra = sum(
            p.goles_contra for p in partidos
        )

        # Asistencia a entrenamientos por jugador.
        por_jugador: dict[int, list[bool]] = defaultdict(list)

        for asistencia in asistencias:
            por_jugador[asistencia.jugador_id].append(
                asistencia.asistio
            )

        porcentajes = [
            _porcentaje(sum(v), len(v))
            for v in por_jugador.values()
        ]

        promedio_asistencia = (
            round(sum(porcentajes) / len(porcentajes), 2)
            if porcentajes else 0.0
        )

        # Construir el reporte general.
        return ReporteEquipo(
            cantidad_jugadores=len(jugadores),
            jugadores_activos=activos,
            jugadores_inactivos=inactivos,

            total_entrenamientos=len(entrenamientos),
            total_partidos=len(partidos),

            partidos_ganados=ganados,
            partidos_empatados=empatados,
            partidos_perdidos=perdidos,

            goles_totales=goles_favor,
            goles_contra_totales=goles_contra,
            diferencia_goles=goles_favor - goles_contra,

            asistencias_totales=sum(
                e.asistencias for e in estadisticas
            ),

            porcentaje_asistencia_promedio=promedio_asistencia,

            porcentaje_victorias=_porcentaje(
                ganados, len(partidos)
            ),
        )
