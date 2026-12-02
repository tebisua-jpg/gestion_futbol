import io
from PIL import Image

def test_paginas(cliente,jugador):
    for ruta in ['/web','/web/jugadores','/web/entrenamientos','/web/asistencias','/web/partidos','/web/estadisticas']:
        r=cliente.get(ruta); assert r.status_code==200, ruta
    assert jugador['nombre_completo'] in cliente.get('/web/jugadores').text
    assert jugador['nombre_completo'] not in cliente.get('/web/jugadores?q=imposible').text

def test_imagen(cliente,monkeypatch,tmp_path):
    import data.image_storage as storage
    monkeypatch.setattr(storage,'IMAGES_DIR',tmp_path)
    monkeypatch.setenv('STORAGE_BACKEND','local')
    b=io.BytesIO(); Image.new('RGB',(10,10)).save(b,format='PNG')
    r=cliente.post('/multimedia/jugadores',files={'file':('foto.png',b.getvalue(),'image/png')})
    assert r.status_code==200
    assert (tmp_path/r.json()['url'].split('/')[-1]).exists()
    assert cliente.post('/multimedia/jugadores',files={'file':('foto.png',b'bad','image/png')}).status_code==415



# PRUEBAS FRONTEND V2

def test_web_reportes(cliente, jugador):
    respuesta = cliente.get("/web/reportes/resumen")
    assert respuesta.status_code == 200
    assert jugador["nombre_completo"] in respuesta.text


def test_web_entrenamientos(cliente, entrenamiento):
    respuesta = cliente.get("/web/entrenamientos")
    assert respuesta.status_code == 200
    assert entrenamiento["descripcion"] in respuesta.text


def test_web_filtro_entrenamientos(cliente, entrenamiento):
    respuesta = cliente.get(
        "/web/entrenamientos",
        params={"f_tipo_entrenamiento": entrenamiento["tipo_entrenamiento"]}
    )
    assert respuesta.status_code == 200
    assert entrenamiento["descripcion"] in respuesta.text

    respuesta = cliente.get(
        "/web/entrenamientos",
        params={"f_fecha": "1900-01-01"}
    )
    assert respuesta.status_code == 200
    assert entrenamiento["descripcion"] not in respuesta.text


def test_web_filtro_jugadores(cliente, jugador):
    respuesta = cliente.get(
        "/web/jugadores",
        params={"posicion": jugador["posicion"]}
    )
    assert respuesta.status_code == 200
    assert jugador["nombre_completo"] in respuesta.text


def test_web_partidos(cliente, partido):
    respuesta = cliente.get("/web/partidos")
    assert respuesta.status_code == 200
    assert partido["rival"] in respuesta.text


def test_web_modulo_inexistente(cliente):
    respuesta = cliente.get("/web/modulo_inexistente")
    assert respuesta.status_code == 404
