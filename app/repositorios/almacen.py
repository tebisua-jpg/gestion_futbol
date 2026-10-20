"""Almacén: reúne los repositorios CSV de todos los módulos."""

from pathlib import Path

from app.esquemas.asistencia import Asistencia
from app.esquemas.entrenamiento import Entrenamiento
from app.esquemas.estadistica import EstadisticaPartido
from app.esquemas.jugador import Jugador
from app.esquemas.partido import Partido
from app.repositorios.repositorio_csv import RepositorioCSV


class Almacen:
    """Crea (si no existen) y expone los cinco archivos CSV de la aplicación."""

    def __init__(self, directorio: Path) -> None:
        self.directorio = Path(directorio)
        self.jugadores = RepositorioCSV(self.directorio / "jugadores.csv", Jugador)
        self.entrenamientos = RepositorioCSV(
            self.directorio / "entrenamientos.csv", Entrenamiento
        )
        self.asistencias = RepositorioCSV(self.directorio / "asistencias.csv", Asistencia)
        self.partidos = RepositorioCSV(self.directorio / "partidos.csv", Partido)
        self.estadisticas = RepositorioCSV(
            self.directorio / "estadisticas.csv", EstadisticaPartido
        )
