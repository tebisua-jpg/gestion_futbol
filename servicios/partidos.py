"""Lógica de negocio del módulo Partidos."""

from app.excepciones import ConflictoError
from models.partido import Partido, PartidoBase
from data.csv.almacen import Almacen
from servicios.base import ServicioCRUD
from servicios.jugadores import normalizar_texto


class ServicioPartidos(ServicioCRUD[Partido, PartidoBase]):
    etiqueta = "el partido"

    def __init__(self, almacen: Almacen) -> None:
        super().__init__(almacen, almacen.partidos)

    def listar(
        self, rival: str | None = None, competencia: str | None = None
    ) -> list[Partido]:
        partidos = self.repositorio.listar()
        if rival and rival.strip():
            buscado = normalizar_texto(rival.strip())
            partidos = [p for p in partidos if buscado in normalizar_texto(p.rival)]
        if competencia and competencia.strip():
            buscado = normalizar_texto(competencia.strip())
            partidos = [p for p in partidos if buscado in normalizar_texto(p.competencia)]
        return partidos

    def _validar_datos(self, datos: PartidoBase, id_actual: int | None = None) -> None:
        if id_actual is None:
            return
        # Al actualizar, los goles a favor no pueden quedar por debajo de los
        # goles que ya se atribuyeron a los jugadores en este partido.
        goles_jugadores = sum(
            e.goles for e in self.almacen.estadisticas.listar() if e.partido_id == id_actual
        )
        if datos.goles_favor < goles_jugadores:
            raise ConflictoError(
                f"Los goles a favor ({datos.goles_favor}) no pueden ser menores que los "
                f"goles ya registrados por los jugadores en este partido ({goles_jugadores})."
            )

    def _validar_eliminacion(self, id_: int) -> None:
        if any(e.partido_id == id_ for e in self.almacen.estadisticas.listar()):
            raise ConflictoError(
                "No se puede eliminar el partido porque tiene estadísticas de jugadores "
                "registradas. Elimine primero esas estadísticas."
            )
