"""Lógica de negocio del módulo Asistencias."""

from app.excepciones import ConflictoError
from app.esquemas.asistencia import Asistencia, AsistenciaBase
from app.repositorios.almacen import Almacen
from app.servicios.base import ServicioCRUD, exigir


class ServicioAsistencias(ServicioCRUD[Asistencia, AsistenciaBase]):
    etiqueta = "la asistencia"

    def __init__(self, almacen: Almacen) -> None:
        super().__init__(almacen, almacen.asistencias)

    def listar(
        self,
        jugador_id: int | None = None,
        entrenamiento_id: int | None = None,
    ) -> list[Asistencia]:
        asistencias = self.repositorio.listar()
        if jugador_id is not None:
            asistencias = [a for a in asistencias if a.jugador_id == jugador_id]
        if entrenamiento_id is not None:
            asistencias = [a for a in asistencias if a.entrenamiento_id == entrenamiento_id]
        return asistencias

    def _validar_datos(self, datos: AsistenciaBase, id_actual: int | None = None) -> None:
        exigir(self.almacen.jugadores, datos.jugador_id, "el jugador")
        exigir(self.almacen.entrenamientos, datos.entrenamiento_id, "el entrenamiento")
        for existente in self.repositorio.listar():
            if (
                existente.id != id_actual
                and existente.jugador_id == datos.jugador_id
                and existente.entrenamiento_id == datos.entrenamiento_id
            ):
                raise ConflictoError(
                    "Ya existe una asistencia registrada para ese jugador en ese "
                    f"entrenamiento (id {existente.id})."
                )
