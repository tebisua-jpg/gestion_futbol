"""Lógica de negocio del módulo Jugadores."""

import unicodedata

from app.excepciones import ConflictoError, SolicitudInvalidaError
from models.jugador import EstadoJugador, Jugador, JugadorBase, Posicion
from data.csv.almacen import Almacen
from servicios.base import ServicioCRUD


def normalizar_texto(texto: str) -> str:
    """Minúsculas y sin tildes, para buscar 'andres' y encontrar 'Andrés'."""
    descompuesto = unicodedata.normalize("NFD", texto.casefold())
    return "".join(c for c in descompuesto if unicodedata.category(c) != "Mn")


class ServicioJugadores(ServicioCRUD[Jugador, JugadorBase]):
    etiqueta = "el jugador"

    def __init__(self, almacen: Almacen) -> None:
        super().__init__(almacen, almacen.jugadores)

    # ------------------------------------------------------------------
    # Consultas
    # ------------------------------------------------------------------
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

    def buscar(
        self,
        nombre: str | None = None,
        numero_camiseta: int | None = None,
    ) -> list[Jugador]:
        """Busca por parte del nombre (sin distinguir mayúsculas ni tildes) y/o camiseta."""
        if not (nombre and nombre.strip()) and numero_camiseta is None:
            raise SolicitudInvalidaError(
                "Debe indicar al menos un criterio de búsqueda: 'nombre' o 'numero_camiseta'."
            )
        jugadores = self.repositorio.listar()
        if nombre and nombre.strip():
            buscado = normalizar_texto(nombre.strip())
            jugadores = [j for j in jugadores if buscado in normalizar_texto(j.nombre_completo)]
        if numero_camiseta is not None:
            jugadores = [j for j in jugadores if j.numero_camiseta == numero_camiseta]
        return jugadores

    # ------------------------------------------------------------------
    # Reglas de negocio
    # ------------------------------------------------------------------
    def _validar_datos(self, datos: JugadorBase, id_actual: int | None = None) -> None:
        # Los jugadores inactivos liberan su camiseta (quedan como histórico).
        if datos.estado == EstadoJugador.INACTIVO:
            return
        for jugador in self.repositorio.listar():
            if (
                jugador.id != id_actual
                and jugador.estado != EstadoJugador.INACTIVO
                and jugador.numero_camiseta == datos.numero_camiseta
            ):
                raise ConflictoError(
                    f"El número de camiseta {datos.numero_camiseta} ya está asignado "
                    f"al jugador '{jugador.nombre_completo}' (id {jugador.id})."
                )

    def dar_de_baja(self, id_: int) -> Jugador:
        """Borrado lógico: el jugador pasa a 'inactivo' y se conserva su histórico."""
        jugador = self.obtener(id_)
        if jugador.estado == EstadoJugador.INACTIVO:
            return jugador
        datos = JugadorBase(**{**jugador.model_dump(exclude={"id"}), "estado": EstadoJugador.INACTIVO})
        return self.repositorio.actualizar(id_, datos)  # type: ignore[return-value]

    def eliminar_permanente(self, id_: int) -> Jugador:
        """Borrado físico. Solo si el jugador no tiene asistencias ni estadísticas."""
        jugador = self.obtener(id_)
        self._validar_eliminacion(id_)
        self.repositorio.eliminar(id_)
        return jugador

    def _validar_eliminacion(self, id_: int) -> None:
        tiene_asistencias = any(a.jugador_id == id_ for a in self.almacen.asistencias.listar())
        tiene_estadisticas = any(e.jugador_id == id_ for e in self.almacen.estadisticas.listar())
        if tiene_asistencias or tiene_estadisticas:
            raise ConflictoError(
                "No se puede eliminar definitivamente el jugador porque tiene asistencias o "
                "estadísticas asociadas. Use la baja lógica (sin 'permanente') para conservar "
                "su histórico."
            )
