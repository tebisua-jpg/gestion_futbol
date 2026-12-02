"""Tablas relacionales; los esquemas Pydantic conservan las validaciones de entrada."""
from datetime import date
from sqlmodel import SQLModel, Field
from sqlalchemy import UniqueConstraint, Index, text

class JugadorDB(SQLModel, table=True):
    __tablename__ = 'jugadores'
    __table_args__ = (Index('uq_camiseta_activa', 'numero_camiseta', unique=True, postgresql_where=text("estado != 'inactivo'"), sqlite_where=text("estado != 'inactivo'")),)
    id: int | None = Field(default=None, primary_key=True)
    nombre_completo: str
    edad: int
    posicion: str
    numero_camiseta: int
    estatura: float
    peso: float
    foto: str | None = None
    estado: str

class EntrenamientoDB(SQLModel, table=True):
    __tablename__ = 'entrenamientos'
    id: int | None = Field(default=None, primary_key=True)
    fecha: date
    tipo_entrenamiento: str
    duracion_minutos: int
    descripcion: str

class PartidoDB(SQLModel, table=True):
    __tablename__ = 'partidos'
    id: int | None = Field(default=None, primary_key=True)
    rival: str
    competencia: str
    fecha: date
    goles_favor: int
    goles_contra: int

class AsistenciaDB(SQLModel, table=True):
    __tablename__ = 'asistencias'
    __table_args__ = (UniqueConstraint('jugador_id', 'entrenamiento_id'),)
    id: int | None = Field(default=None, primary_key=True)
    jugador_id: int = Field(foreign_key='jugadores.id')
    entrenamiento_id: int = Field(foreign_key='entrenamientos.id')
    asistio: bool

class EstadisticaDB(SQLModel, table=True):
    __tablename__ = 'estadisticas'
    __table_args__ = (UniqueConstraint('jugador_id', 'partido_id'),)
    id: int | None = Field(default=None, primary_key=True)
    jugador_id: int = Field(foreign_key='jugadores.id')
    partido_id: int = Field(foreign_key='partidos.id')
    minutos_jugados: int
    goles: int
    asistencias: int
    remates: int
    pases_completados: int
    tarjetas_amarillas: int
    tarjetas_rojas: int
