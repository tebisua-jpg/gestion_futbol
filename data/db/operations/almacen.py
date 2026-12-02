from models import tablas as t
from models.jugador import Jugador
from models.entrenamiento import Entrenamiento
from models.partido import Partido
from models.asistencia import Asistencia
from models.estadistica import EstadisticaPartido
from data.db.operations.repositorio_db import RepositorioDB

class AlmacenDB:
    def __init__(self, engine):
        self.directorio = 'Base de datos SQL'
        for nombre, tabla, esquema in [('jugadores',t.JugadorDB,Jugador),('entrenamientos',t.EntrenamientoDB,Entrenamiento),('partidos',t.PartidoDB,Partido),('asistencias',t.AsistenciaDB,Asistencia),('estadisticas',t.EstadisticaDB,EstadisticaPartido)]:
            setattr(self,nombre,RepositorioDB(engine,tabla,esquema))
