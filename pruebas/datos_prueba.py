"""Constructores de datos válidos para las pruebas."""


def datos_jugador(**cambios) -> dict:
    datos = {
        "nombre_completo": "Andrés Felipe Castro",
        "edad": 24,
        "posicion": "delantero",
        "numero_camiseta": 9,
        "estatura": 1.80,
        "peso": 75.5,
        "foto": "https://ejemplo.com/castro.jpg",
        "estado": "activo",
    }
    datos.update(cambios)
    return datos


def datos_entrenamiento(**cambios) -> dict:
    datos = {
        "fecha": "2026-10-05",
        "tipo_entrenamiento": "fisico",
        "duracion_minutos": 90,
        "descripcion": "Trabajo de resistencia aeróbica y fuerza.",
    }
    datos.update(cambios)
    return datos


def datos_partido(**cambios) -> dict:
    datos = {
        "rival": "Deportivo Cali",
        "competencia": "Liga BetPlay",
        "fecha": "2026-10-04",
        "goles_favor": 2,
        "goles_contra": 1,
    }
    datos.update(cambios)
    return datos


def datos_asistencia(jugador_id: int, entrenamiento_id: int, asistio: bool = True) -> dict:
    return {
        "jugador_id": jugador_id,
        "entrenamiento_id": entrenamiento_id,
        "asistio": asistio,
    }


def datos_estadistica(jugador_id: int, partido_id: int, **cambios) -> dict:
    datos = {
        "jugador_id": jugador_id,
        "partido_id": partido_id,
        "minutos_jugados": 90,
        "goles": 1,
        "asistencias": 0,
        "remates": 3,
        "pases_completados": 25,
        "tarjetas_amarillas": 0,
        "tarjetas_rojas": 0,
    }
    datos.update(cambios)
    return datos
