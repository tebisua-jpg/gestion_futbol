"""Manejadores de errores: respuestas JSON en español."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.excepciones import ErrorAplicacion

# Traducción de los códigos de error más comunes de Pydantic.
TRADUCCIONES = {
    "missing": "Este campo es obligatorio.",
    "int_parsing": "Debe ser un número entero válido.",
    "int_from_float": "Debe ser un número entero, sin decimales.",
    "int_type": "Debe ser un número entero.",
    "float_parsing": "Debe ser un número decimal válido.",
    "float_type": "Debe ser un número.",
    "bool_parsing": "Debe ser un valor lógico válido (true o false).",
    "bool_type": "Debe ser un valor lógico (true o false).",
    "string_type": "Debe ser un texto.",
    "string_too_short": "El texto es demasiado corto (mínimo {min_length} caracteres).",
    "string_too_long": "El texto es demasiado largo (máximo {max_length} caracteres).",
    "greater_than": "Debe ser mayor que {gt}.",
    "greater_than_equal": "Debe ser mayor o igual a {ge}.",
    "less_than": "Debe ser menor que {lt}.",
    "less_than_equal": "Debe ser menor o igual a {le}.",
    "enum": "Valor no permitido. Opciones válidas: {expected}.",
    "date_parsing": "Debe ser una fecha válida en formato AAAA-MM-DD.",
    "date_from_datetime_parsing": "Debe ser una fecha válida en formato AAAA-MM-DD.",
    "date_type": "Debe ser una fecha válida en formato AAAA-MM-DD.",
    "json_invalid": "El cuerpo de la petición no es un JSON válido.",
    "model_attributes_type": "El cuerpo de la petición debe ser un objeto JSON.",
}


def _traducir_error(error: dict) -> dict:
    """Convierte un error de validación de Pydantic en un mensaje en español."""
    ubicacion = [str(parte) for parte in error.get("loc", ())]
    if ubicacion and ubicacion[0] == "body":
        ubicacion = ubicacion[1:]
    campo = ".".join(ubicacion) or "cuerpo"

    tipo = error.get("type", "")
    contexto = error.get("ctx") or {}
    mensaje = error.get("msg", "Valor inválido.")

    if tipo == "value_error":
        # Errores lanzados por nuestros validadores (ya vienen en español).
        mensaje = mensaje.removeprefix("Value error, ")
    elif tipo in TRADUCCIONES:
        try:
            mensaje = TRADUCCIONES[tipo].format(**contexto)
        except (KeyError, IndexError):
            mensaje = TRADUCCIONES[tipo]

    return {"campo": campo, "mensaje": mensaje}


def registrar_manejadores_de_errores(app: FastAPI) -> None:
    """Registra los manejadores de errores en la aplicación."""

    @app.exception_handler(ErrorAplicacion)
    async def manejar_error_aplicacion(_: Request, error: ErrorAplicacion):
        return JSONResponse(
            status_code=error.codigo_http, content={"detalle": error.mensaje}
        )

    @app.exception_handler(RequestValidationError)
    async def manejar_error_validacion(_: Request, error: RequestValidationError):
        return JSONResponse(
            status_code=422,
            content={
                "detalle": "La petición contiene datos inválidos.",
                "errores": [_traducir_error(e) for e in error.errors()],
            },
        )
