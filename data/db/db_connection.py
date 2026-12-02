"""Conexion PostgreSQL (Neon) o SQLite para desarrollo."""
import os
from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
from sqlalchemy import event

load_dotenv()

def crear_motor(url=None):
    url = url or os.environ['DATABASE_URL']
    if url.startswith('postgresql://'):
        url = url.replace('postgresql://', 'postgresql+psycopg://', 1)
    engine = create_engine(url, pool_pre_ping=True, connect_args={'check_same_thread': False} if url.startswith('sqlite') else {})
    if url.startswith('sqlite'):
        @event.listens_for(engine, 'connect')
        def activar_fk(connection, _):
            connection.execute('PRAGMA foreign_keys=ON')
    from models import tablas
    SQLModel.metadata.create_all(engine)
    return engine

def get_session(engine):
    with Session(engine) as session:
        yield session
