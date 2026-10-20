"""Lógica de negocio del módulo Estadísticas de partidos."""

from app.excepciones import ConflictoError
from app.esquemas.estadistica import EstadisticaBase, EstadisticaPartido
from app.repositorios.almacen import Almacen
from app.servicios.base import ServicioCRUD, exigir


class ServicioEstadisticas(ServicioCRUD[EstadisticaPartido, EstadisticaBase]):
    etiqueta = "la estadística"

    def __init__(self, almacen: Almacen) -> None:
        super().__init__(almacen, almacen.estadisticas)

    def listar(
        self,
        jugador_id: int | None = None,
        partido_id: int | None = None,
    ) -> list[EstadisticaPartido]:
        estadisticas = self.repositorio.listar()
        if jugador_id is not None:
            estadisticas = [e for e in estadisticas if e.jugador_id == jugador_id]
        if partido_id is not None:
            estadisticas = [e for e in estadisticas if e.partido_id == partido_id]
        return estadisticas

    def _validar_datos(self, datos: EstadisticaBase, id_actual: int | None = None) -> None:
        exigir(self.almacen.jugadores, datos.jugador_id, "el jugador")
        partido = exigir(self.almacen.partidos, datos.partido_id, "el partido")

        # Las demás estadísticas del mismo partido (sin contar la que se edita).
        del_partido = [
            e
            for e in self.repositorio.listar()
            if e.partido_id == datos.partido_id and e.id != id_actual
        ]

        if any(e.jugador_id == datos.jugador_id for e in del_partido):
            raise ConflictoError(
                "Ya existe una estadística de ese jugador en ese partido. "
                "Edite la existente en lugar de crear otra."
            )

        goles_acumulados = sum(e.goles for e in del_partido) + datos.goles
        if goles_acumulados > partido.goles_favor:
            raise ConflictoError(
                f"Los goles de los jugadores ({goles_acumulados}) superarían los goles "
                f"a favor del partido ({partido.goles_favor})."
            )
