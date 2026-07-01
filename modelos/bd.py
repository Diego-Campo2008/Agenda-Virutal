import os

from sqlalchemy import create_engine, Column, Integer, String, Date ,Float, Text, Enum, Time

from sqlalchemy.orm import DeclarativeBase, sessionmaker
from esquemas.tareas import TipoEnum , EstadoEnum
from dotenv import load_dotenv

load_dotenv()

database_url = os.getenv("DATABASE_URL")

if not database_url:
    raise RuntimeError("Falta configurar la variable de entorno DATABASE_URL.")

if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql+psycopg://", 1)
elif database_url.startswith("postgresql://"):
    database_url = database_url.replace("postgresql://", "postgresql+psycopg://", 1)

conexion_basedatos = create_engine(database_url)

SessionLocal = sessionmaker(bind=conexion_basedatos)

class Base(DeclarativeBase):
    pass

class Tareas(Base):
    __tablename__ = 'tareas'
    id = Column(Integer, primary_key = True,autoincrement = True)
    nombre = Column(String,nullable=False)
    materia = Column(String)
    tipo = Column(Enum(TipoEnum))
    fecha_de_entrega = Column(Date)
    hora_entrega = Column(Time)
    tiempo = Column(Float)
    descripcion = Column(Text)
    estado = Column(Enum(EstadoEnum))

Base.metadata.create_all(conexion_basedatos)

def obtener_coneccion_a_bd():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

