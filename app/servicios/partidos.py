"""Lógica de negocio del módulo Partidos."""

from app.excepciones import ConflictoError
from app.esquemas.partido import Partido, PartidoBase
from app.repositorios.almacen import Almacen
from app.servicios.base import ServicioCRUD


class ServicioPartidos(ServicioCRUD[Partido, PartidoBase]):
    etiqueta = "el partido"

    def __init__(self, almacen: Almacen) -> None:
        super().__init__(almacen, almacen.partidos)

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
