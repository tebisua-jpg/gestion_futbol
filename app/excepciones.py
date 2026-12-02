"""Excepciones propias de la aplicación.

Cada excepción lleva asociado el código HTTP con el que se responderá
(ver ``manejadores_errores.py``).
"""


class ErrorAplicacion(Exception):
    """Error base de la aplicación."""

    codigo_http = 500

    def __init__(self, mensaje: str) -> None:
        super().__init__(mensaje)
        self.mensaje = mensaje


class NoEncontradoError(ErrorAplicacion):
    """El recurso solicitado no existe (404)."""

    codigo_http = 404


class SolicitudInvalidaError(ErrorAplicacion):
    """La petición es válida en formato pero no se puede atender tal cual (400)."""

    codigo_http = 400


class ConflictoError(ErrorAplicacion):
    """La operación viola una regla de negocio o de integridad (409)."""

    codigo_http = 409


class ErrorDePersistencia(ErrorAplicacion):
    """Problema al leer o escribir los archivos CSV (500)."""

    codigo_http = 500
