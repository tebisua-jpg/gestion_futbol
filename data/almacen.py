import os
from data.csv.almacen import Almacen

def crear_almacen(directorio, forzar_csv=False):
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass
    if not forzar_csv and os.getenv('DATABASE_URL'):
        from data.db.db_connection import crear_motor
        from data.db.operations.almacen import AlmacenDB
        return AlmacenDB(crear_motor())
    return Almacen(directorio)
