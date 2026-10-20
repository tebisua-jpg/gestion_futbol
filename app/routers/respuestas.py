"""Descripciones de respuestas de error reutilizables en Swagger."""

from app.esquemas.comunes import MensajeError

RESPUESTA_404 = {
    404: {"model": MensajeError, "description": "El recurso solicitado no existe."}
}
RESPUESTA_409 = {
    409: {
        "model": MensajeError,
        "description": "La operación viola una regla de negocio o de integridad.",
    }
}
RESPUESTAS_404_409 = {**RESPUESTA_404, **RESPUESTA_409}
