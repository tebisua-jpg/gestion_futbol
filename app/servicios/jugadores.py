"""Lógica de negocio del módulo Jugadores."""

from app.excepciones import ConflictoError
from app.esquemas.jugador import EstadoJugador, Jugador, JugadorBase, Posicion
from app.repositorios.almacen import Almacen
from app.servicios.base import ServicioCRUD


class ServicioJugadores(ServicioCRUD[Jugador, JugadorBase]):
    etiqueta = "el jugador"

    def __init__(self, almacen: Almacen) -> None:
        super().__init__(almacen, almacen.jugadores)

    def listar(
        self,
        posicion: Posicion | None = None,
        estado: EstadoJugador | None = None,
    ) -> list[Jugador]:
        jugadores = self.repositorio.listar()
        if posicion is not None:
            jugadores = [j for j in jugadores if j.posicion == posicion]
        if estado is not None:
            jugadores = [j for j in jugadores if j.estado == estado]
        return jugadores

    def _validar_datos(self, datos: JugadorBase, id_actual: int | None = None) -> None:
        for jugador in self.repositorio.listar():
            if jugador.id != id_actual and jugador.numero_camiseta == datos.numero_camiseta:
                raise ConflictoError(
                    f"El número de camiseta {datos.numero_camiseta} ya está asignado "
                    f"al jugador '{jugador.nombre_completo}' (id {jugador.id})."
                )

    def _validar_eliminacion(self, id_: int) -> None:
        tiene_asistencias = any(a.jugador_id == id_ for a in self.almacen.asistencias.listar())
        tiene_estadisticas = any(e.jugador_id == id_ for e in self.almacen.estadisticas.listar())
        if tiene_asistencias or tiene_estadisticas:
            raise ConflictoError(
                "No se puede eliminar el jugador porque tiene asistencias o estadísticas "
                "asociadas. Elimine primero esos registros."
            )
