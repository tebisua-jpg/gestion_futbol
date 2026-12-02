from fastapi import APIRouter, UploadFile
from data.image_storage import save_image
router=APIRouter(tags=['Multimedia'])
@router.post('/multimedia/jugadores')
def subir_foto(file: UploadFile):
    return {'url':save_image(file)}
