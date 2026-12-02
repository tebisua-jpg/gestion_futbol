from fastapi import APIRouter, UploadFile
from data.image_storage import save_image
router=APIRouter(tags=['Multimedia'])
@router.post('/multimedia/jugadores')
def subir_foto(file: UploadFile):
    return {'url':save_image(file)}


import os
import re
from fastapi import HTTPException
from fastapi.responses import Response

@router.get('/multimedia/fotos/{nombre}', include_in_schema=False)
def consultar_foto(nombre: str):
    if not re.fullmatch(r"[a-f0-9]{32}\.(jpg|png|webp)", nombre):
        raise HTTPException(404, "Fotografia no encontrada")

    from supabase import create_client

    client = create_client(
        os.environ["SUPABASE_URL"],
        os.environ["SUPABASE_SERVICE_KEY"]
    )

    bucket = client.storage.from_(
        os.environ["SUPABASE_BUCKET"]
    )

    try:
        contenido = bucket.download("jugadores/" + nombre)
    except Exception:
        raise HTTPException(404, "Fotografia no disponible")

    extension = nombre.rsplit(".", 1)[1]

    tipos = {
        "jpg": "image/jpeg",
        "png": "image/png",
        "webp": "image/webp"
    }

    return Response(
        content=contenido,
        media_type=tipos[extension],
        headers={
            "Cache-Control": "private, no-store",
            "X-Content-Type-Options": "nosniff"
        }
    )
