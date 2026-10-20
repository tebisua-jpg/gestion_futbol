"""Cálculo de los reportes de jugador y de equipo."""

from collections import defaultdict

from app.esquemas.reportes import ReporteEquipo, ReporteJugador
from app.repositorios.almacen import Almacen
from app.servicios.base import exigir


def _porcentaje(parte: int, total: int) -> float:
    """Porcentaje redondeado a 2 decimales (0 si el total es 0)."""
    return round(parte * 100 / total, 2) if total else 0.0


class ServicioReportes:
    def __init__(self, almacen: Almacen) -> None:
        self.almacen = almacen

    def reporte_jugador(self, jugador_id: int) -> ReporteJugador:
        jugador = exigir(self.almacen.jugadores, jugador_id, "el jugador")

        estadisticas = [e for e in self.almacen.estadisticas.listar() if e.jugador_id == jugador_id]
        jugados = [e for e in estadisticas if e.minutos_jugados > 0]
        promedio = round(sum(e.minutos_jugados for e in jugados) / len(jugados), 2) if jugados else 0.0

        asistencias = [a for a in self.almacen.asistencias.listar() if a.jugador_id == jugador_id]
        asistidos = sum(1 for a in asistencias if a.asistio)

        return ReporteJugador(
            jugador_id=jugador.id,
            nombre_completo=jugador.nombre_completo,
            partidos_jugados=len(jugados),
            goles=sum(e.goles for e in estadisticas),
            asistencias=sum(e.asistencias for e in estadisticas),
            promedio_minutos=promedio,
            porcentaje_asistencia=_porcentaje(asistidos, len(asistencias)),
            entrenamientos_registrados=len(asistencias),
            entrenamientos_asistidos=asistidos,
        )

    def reporte_equipo(self) -> ReporteEquipo:
        partidos = self.almacen.partidos.listar()
        estadisticas = self.almacen.estadisticas.listar()

        # Porcentaje de asistencia de cada jugador con registros; luego se promedia.
        por_jugador: dict[int, list[bool]] = defaultdict(list)
        for asistencia in self.almacen.asistencias.listar():
            por_jugador[asistencia.jugador_id].append(asistencia.asistio)
        porcentajes = [_porcentaje(sum(v), len(v)) for v in por_jugador.values()]
        promedio = round(sum(porcentajes) / len(porcentajes), 2) if porcentajes else 0.0

        return ReporteEquipo(
            cantidad_jugadores=len(self.almacen.jugadores.listar()),
            total_partidos=len(partidos),
            goles_totales=sum(p.goles_favor for p in partidos),
            goles_contra_totales=sum(p.goles_contra for p in partidos),
            asistencias_totales=sum(e.asistencias for e in estadisticas),
            porcentaje_asistencia_promedio=promedio,
        )
