from datetime import date,time
from pydantic import BaseModel,field_validator
from fastapi import HTTPException
import enum

class TipoEnum(str, enum.Enum):
    estudio = "Estudio"
    tarea = "Tarea"
    repaso = "Repaso"
    prueba = "Prueba"
    otra = "Otra"

class EstadoEnum(str, enum.Enum):
    no_entregado = "No entregado"
    ninguno = "Ninguno"
    entregado = "Entregado"

class TareaCrear(BaseModel):
    nombre: str
    materia: str
    tipo: TipoEnum
    fecha_entrega: date
    hora_entrega: time
    tiempo: float
    descripcion: str
    estado: EstadoEnum
  
class TareaActualizar(BaseModel):
    nombre: str | None = None
    materia: str | None = None
    tipo: TipoEnum | None = None
    fecha_entrega: date | None = None
    hora_entrega: time | None = None
    tiempo: float | None = None
    descripcion: str | None = None
    estado: EstadoEnum | None = None
    class Config:
        from_attributes = True

    # @field_validator("fecha_entrega",mode="before")
    # def formato(cls,v):
    #     if v is None:
    #         return v
    #     if isinstance(v, str):
    #         v = date.fromisoformat(v)
    #     if v < datetime.now().date():
    #         raise ValueError("La fecha de entrega no puede ser menor a la fecha actual")
    #     return v