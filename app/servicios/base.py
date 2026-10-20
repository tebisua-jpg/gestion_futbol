"""Servicio base con el CRUD común a todos los módulos."""

from typing import Generic, TypeVar

from pydantic import BaseModel

from app.excepciones import NoEncontradoError
from app.repositorios.almacen import Almacen
from app.repositorios.repositorio_csv import RepositorioCSV

Modelo = TypeVar("Modelo", bound=BaseModel)
Entrada = TypeVar("Entrada", bound=BaseModel)


def exigir(repositorio: RepositorioCSV, id_: int, etiqueta: str):
    """Devuelve el registro con ese id o lanza ``NoEncontradoError``."""
    registro = repositorio.obtener(id_)
    if registro is None:
        raise NoEncontradoError(f"No se encontró {etiqueta} con id {id_}.")
    return registro


class ServicioCRUD(Generic[Modelo, Entrada]):
    """Operaciones CRUD con ganchos de validación para las subclases."""

    etiqueta = "el registro"

    def __init__(self, almacen: Almacen, repositorio: RepositorioCSV[Modelo]) -> None:
        self.almacen = almacen
        self.repositorio = repositorio

    # Ganchos que las subclases pueden sobrescribir ---------------------
    def _validar_datos(self, datos: Entrada, id_actual: int | None = None) -> None:
        """Valida reglas de negocio antes de crear (id_actual=None) o actualizar."""

    def _validar_eliminacion(self, id_: int) -> None:
        """Valida que el registro pueda eliminarse."""

    # CRUD ---------------------------------------------------------------
    def listar(self) -> list[Modelo]:
        return self.repositorio.listar()

    def obtener(self, id_: int) -> Modelo:
        return exigir(self.repositorio, id_, self.etiqueta)

    def crear(self, datos: Entrada) -> Modelo:
        self._validar_datos(datos)
        return self.repositorio.crear(datos)

    def actualizar(self, id_: int, datos: Entrada) -> Modelo:
        self.obtener(id_)
        self._validar_datos(datos, id_)
        return self.repositorio.actualizar(id_, datos)  # type: ignore[return-value]

    def eliminar(self, id_: int) -> None:
        self.obtener(id_)
        self._validar_eliminacion(id_)
        self.repositorio.eliminar(id_)
