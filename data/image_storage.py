import os, uuid, io
from pathlib import Path
from PIL import Image, UnidentifiedImageError
from fastapi import HTTPException, UploadFile
IMAGES_DIR = Path(__file__).resolve().parent.parent / 'datos' / 'images'

def save_image(file: UploadFile):
    content = file.file.read(5*1024*1024+1)
    if len(content)>5*1024*1024: raise HTTPException(413,'Maximo 5 MB')
    formats={'JPEG':('jpg','image/jpeg'),'PNG':('png','image/png'),'WEBP':('webp','image/webp')}
    try:
        with Image.open(io.BytesIO(content)) as img:
            fmt=img.format
            if img.width*img.height>20000000: raise ValueError()
            img.verify()
        ext,mime=formats[fmt]
    except (ValueError,KeyError,UnidentifiedImageError,OSError,Image.DecompressionBombError):
        raise HTTPException(415,'Imagen JPEG, PNG o WEBP valida requerida')
    name=uuid.uuid4().hex+'.'+ext
    if os.getenv('STORAGE_BACKEND')=='supabase':
        from supabase import create_client
        client=create_client(os.environ['SUPABASE_URL'],os.environ['SUPABASE_SERVICE_KEY'])
        bucket=client.storage.from_(os.environ['SUPABASE_BUCKET'])
        path='jugadores/'+name
        bucket.upload(path,content,{'content-type':mime})
        return bucket.get_public_url(path)
    IMAGES_DIR.mkdir(parents=True,exist_ok=True)
    (IMAGES_DIR/name).write_bytes(content)
    return '/images/'+name
