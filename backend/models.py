from sqlalchemy import Column, Integer, String, Date, ForeignKey, Float
from sqlalchemy.orm import relationship
from backend.database import Base


class Persona(Base):
    __tablename__ = "persona"
    id = Column(Integer, primary_key=True, index=True)
    cedula = Column(Integer, unique=True, index=True)
    nombre = Column(String, index=True)
    apellido = Column(String, index=True)
    def __repr__(self):
        return f"<Persona(nombre={self.nombre}, apellido={self.apellido}, cedula={self.cedula})>"


class Juego(Base):
    __tablename__ = "juego"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, index=True)


class JuegoPersona(Base):
    __tablename__ = "juego_persona"
    id = Column(Integer, primary_key=True, index=True)
    id_juego = Column(Integer, ForeignKey("juego.id"))
    id_persona = Column(Integer, ForeignKey("persona.id"))
    juego = relationship("Juego")
    persona = relationship("Persona")


class Resultado(Base):
    __tablename__ = "resultado"
    id = Column(Integer, primary_key=True, index=True)
    id_juego_persona = Column(Integer, ForeignKey("juego_persona.id"))
    score_principal = Column(Integer, default=0)
    score_desempate = Column(Integer, default=0)
    juego_persona = relationship("JuegoPersona")
