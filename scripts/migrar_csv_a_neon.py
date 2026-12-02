
"""Migra los registros originales de CSV a PostgreSQL (Neon)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import text
from sqlmodel import Session, select

from app.config import obtener_directorio_datos
from data.almacen import crear_almacen
from data.db.db_connection import crear_motor
from models import tablas as t


ENTIDADES = [
    ("jugadores", t.JugadorDB),
    ("entrenamientos", t.EntrenamientoDB),
    ("partidos", t.PartidoDB),
    ("asistencias", t.AsistenciaDB),
    ("estadisticas", t.EstadisticaDB),
]


def migrar():
    origen = crear_almacen(
        obtener_directorio_datos(),
        forzar_csv=True,
    )

    motor = crear_motor()

    if motor.dialect.name != "postgresql":
        raise RuntimeError(
            "La base de datos de destino no es PostgreSQL."
        )

    registros = {
        nombre: getattr(origen, nombre).listar()
        for nombre, _ in ENTIDADES
    }

    print("\nREGISTROS ENCONTRADOS EN LOS CSV")
    print("-" * 45)

    for nombre, filas in registros.items():
        print(f"{nombre}: {len(filas)}")

    if not registros["jugadores"]:
        print("No se encontraron jugadores. Migracion cancelada.")
        return

    with Session(motor) as sesion:
        try:
            # Evitar duplicados o sobrescribir datos existentes.
            for nombre, tabla in ENTIDADES:
                existente = sesion.exec(
                    select(tabla).limit(1)
                ).first()

                if existente is not None:
                    print(
                        f"La tabla {nombre} ya contiene datos. "
                        "Migracion cancelada."
                    )
                    return

            print("\nINICIANDO MIGRACION")
            print("-" * 45)

            # Primero se insertan las entidades principales.
            # Despues se insertan las entidades dependientes.
            for nombre, tabla in ENTIDADES:
                for registro in registros[nombre]:
                    datos = registro.model_dump(mode="json")
                    fila = tabla.model_validate(datos)
                    sesion.add(fila)

                sesion.flush()

                print(
                    f"{nombre}: "
                    f"{len(registros[nombre])} registros insertados."
                )

            # Ajustar las secuencias de PostgreSQL para que
            # los nuevos registros no repitan identificadores.
            for nombre, _ in ENTIDADES:
                sesion.execute(
                    text(
                        f"""
                        SELECT setval(
                            pg_get_serial_sequence('{nombre}', 'id'),
                            COALESCE(
                                (SELECT MAX(id) FROM {nombre}), 1
                            ),
                            EXISTS(SELECT 1 FROM {nombre})
                        )
                        """
                    )
                )

            sesion.commit()

            print("\nMIGRACION COMPLETADA CORRECTAMENTE")
            print("-" * 45)

            total = sum(
                len(filas) for filas in registros.values()
            )

            print(f"Total de registros migrados: {total}")

        except Exception:
            sesion.rollback()
            print("\nERROR: Se revirtieron las inserciones.")
            raise


if __name__ == "__main__":
    migrar()
