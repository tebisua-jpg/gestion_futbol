"""Repositorio genérico que persiste entidades Pydantic en un archivo CSV."""

import csv
import os
import tempfile
import threading
from pathlib import Path
from typing import Generic, TypeVar

from pydantic import BaseModel, ValidationError

from app.excepciones import ErrorDePersistencia

Modelo = TypeVar("Modelo", bound=BaseModel)


class RepositorioCSV(Generic[Modelo]):
    """CRUD sobre un archivo CSV.

    - Si el archivo no existe, se crea con su fila de encabezados.
    - Los ids son autoincrementales (máximo existente + 1).
    - La escritura es atómica: se escribe en un temporal y luego se reemplaza.
    """

    def __init__(self, ruta: Path, modelo: type[Modelo]) -> None:
        self.ruta = Path(ruta)
        self.modelo = modelo
        # El id siempre va primero en el archivo.
        self.campos = ["id"] + [c for c in modelo.model_fields if c != "id"]
        self._candado = threading.RLock()
        self._asegurar_archivo()

    # ------------------------------------------------------------------
    # Archivo
    # ------------------------------------------------------------------
    def _asegurar_archivo(self) -> None:
        """Crea la carpeta y el archivo (con encabezados) si no existen."""
        self.ruta.parent.mkdir(parents=True, exist_ok=True)
        if not self.ruta.exists():
            self._escribir_todo([])

    @staticmethod
    def _a_texto(valor: object) -> str:
        if valor is None:
            return ""
        if isinstance(valor, bool):
            return "true" if valor else "false"
        return str(valor)

    def _leer_todo(self) -> list[Modelo]:
        registros: list[Modelo] = []
        with self.ruta.open("r", encoding="utf-8", newline="") as archivo:
            lector = csv.DictReader(archivo)
            for numero_fila, fila in enumerate(lector, start=2):
                datos = {k: (v if v != "" else None) for k, v in fila.items() if k}
                try:
                    registros.append(self.modelo.model_validate(datos))
                except ValidationError as error:
                    raise ErrorDePersistencia(
                        f"Fila {numero_fila} inválida en '{self.ruta.name}': {error.error_count()} error(es)."
                    ) from error
        return registros

    def _escribir_todo(self, registros: list[Modelo]) -> None:
        descriptor, ruta_temporal = tempfile.mkstemp(
            dir=self.ruta.parent, prefix=self.ruta.stem, suffix=".tmp"
        )
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8", newline="") as archivo:
                escritor = csv.DictWriter(archivo, fieldnames=self.campos)
                escritor.writeheader()
                for registro in registros:
                    datos = registro.model_dump(mode="json")
                    escritor.writerow({c: self._a_texto(datos.get(c)) for c in self.campos})
            os.replace(ruta_temporal, self.ruta)
        except Exception:
            if os.path.exists(ruta_temporal):
                os.remove(ruta_temporal)
            raise

    # ------------------------------------------------------------------
    # Operaciones CRUD
    # ------------------------------------------------------------------
    def listar(self) -> list[Modelo]:
        with self._candado:
            self._asegurar_archivo()
            return self._leer_todo()

    def obtener(self, id_: int) -> Modelo | None:
        with self._candado:
            for registro in self.listar():
                if registro.id == id_:  # type: ignore[attr-defined]
                    return registro
            return None

    def crear(self, datos: BaseModel) -> Modelo:
        with self._candado:
            registros = self.listar()
            nuevo_id = max((r.id for r in registros), default=0) + 1  # type: ignore[attr-defined]
            nuevo = self.modelo(id=nuevo_id, **datos.model_dump())
            registros.append(nuevo)
            self._escribir_todo(registros)
            return nuevo

    def actualizar(self, id_: int, datos: BaseModel) -> Modelo | None:
        with self._candado:
            registros = self.listar()
            for posicion, registro in enumerate(registros):
                if registro.id == id_:  # type: ignore[attr-defined]
                    actualizado = self.modelo(id=id_, **datos.model_dump())
                    registros[posicion] = actualizado
                    self._escribir_todo(registros)
                    return actualizado
            return None

    def eliminar(self, id_: int) -> bool:
        with self._candado:
            registros = self.listar()
            restantes = [r for r in registros if r.id != id_]  # type: ignore[attr-defined]
            if len(restantes) == len(registros):
                return False
            self._escribir_todo(restantes)
            return True
