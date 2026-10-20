"""Lógica de negocio del módulo Entrenamientos."""

from app.excepciones import ConflictoError
from app.esquemas.entrenamiento import Entrenamiento, EntrenamientoBase
from app.repositorios.almacen import Almacen
from app.servicios.base import ServicioCRUD


class ServicioEntrenamientos(ServicioCRUD[Entrenamiento, EntrenamientoBase]):
    etiqueta = "el entrenamiento"

    def __init__(self, almacen: Almacen) -> None:
        super().__init__(almacen, almacen.entrenamientos)

    def _validar_eliminacion(self, id_: int) -> None:
        if any(a.entrenamiento_id == id_ for a in self.almacen.asistencias.listar()):
            raise ConflictoError(
                "No se puede eliminar el entrenamiento porque tiene asistencias "
                "registradas. Elimine primero esas asistencias."
            )
