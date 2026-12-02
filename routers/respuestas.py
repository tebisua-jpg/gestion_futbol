"""Descripciones de respuestas de error reutilizables en Swagger."""

from models.comunes import MensajeError

RESPUESTA_400 = {
    400: {"model": MensajeError, "description": "La petición no tiene los criterios necesarios."}
}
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
