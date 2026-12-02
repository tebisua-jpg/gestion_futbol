from sqlmodel import Session, select
from sqlalchemy.exc import IntegrityError
from app.excepciones import ConflictoError

class RepositorioDB:
    def __init__(self, engine, tabla, esquema):
        self.engine, self.tabla, self.esquema = engine, tabla, esquema
    def convertir(self, fila):
        return self.esquema.model_validate(fila.model_dump()) if fila else None
    def listar(self):
        with Session(self.engine) as s:
            return [self.convertir(x) for x in s.exec(select(self.tabla).order_by(self.tabla.id)).all()]
    def obtener(self, id_):
        with Session(self.engine) as s:
            return self.convertir(s.get(self.tabla, id_))
    def guardar(self, s):
        try:
            s.commit()
        except IntegrityError as e:
            s.rollback()
            raise ConflictoError('El registro incumple una restriccion de integridad.') from e
    def crear(self, datos):
        with Session(self.engine) as s:
            fila = self.tabla(**datos.model_dump())
            s.add(fila); self.guardar(s); s.refresh(fila)
            return self.convertir(fila)
    def actualizar(self, id_, datos):
        with Session(self.engine) as s:
            fila = s.get(self.tabla, id_)
            if fila is None: return None
            for k,v in datos.model_dump().items(): setattr(fila,k,v)
            self.guardar(s); s.refresh(fila)
            return self.convertir(fila)
    def eliminar(self, id_):
        with Session(self.engine) as s:
            fila = s.get(self.tabla, id_)
            if fila is None: return False
            s.delete(fila); self.guardar(s); return True
