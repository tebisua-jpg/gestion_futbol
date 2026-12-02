import os
import secrets
import base64
from dotenv import load_dotenv
from fastapi import Request
from fastapi.responses import PlainTextResponse

def instalar_seguridad(app):

    @app.middleware("http")
    async def proteger_acceso(request: Request, call_next):
        load_dotenv()

        if request.url.path == "/salud":
            return await call_next(request)

        if app.state.forzar_csv:
            return await call_next(request)

        usuario = os.getenv("APP_USERNAME", "admin")
        password = os.getenv("APP_PASSWORD", "")

        if not password:
            return PlainTextResponse(
                "Acceso no configurado",
                status_code=503
            )

        authorization = request.headers.get("Authorization", "")

        try:
            esquema, token = authorization.split(" ", 1)

            if esquema.lower() == "basic":
                datos = base64.b64decode(
                    token, validate=True
                ).decode("utf-8")

                nombre, clave = datos.split(":", 1)

                usuario_valido = secrets.compare_digest(
                    nombre.encode("utf-8"),
                    usuario.encode("utf-8")
                )

                clave_valida = secrets.compare_digest(
                    clave.encode("utf-8"),
                    password.encode("utf-8")
                )

                if usuario_valido and clave_valida:
                    return await call_next(request)

        except (ValueError, UnicodeError):
            pass

        return PlainTextResponse(
            "Acceso restringido a Gestion Futbol",
            status_code=401,
            headers={
                "WWW-Authenticate": 'Basic realm="Gestion Futbol", charset="UTF-8"',
                "Cache-Control": "no-store"
            }
        )
