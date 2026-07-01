from esquemas.tareas import TareaCrear
from modelos.bd import Tareas
from repositorios import consultas_bd as c
from fastapi import HTTPException

def cambio_formato_nombre(nombre:str) -> str:
        return nombre.title()

def ver_todos(data):
    if len(data) != 0:
        return True
    else:
        raise HTTPException(status_code=404, detail="No hay datos.")

def ver_id(e):
     if e:
          return True
     else:
          raise HTTPException(status_code= 404, detail="No hay ninguna tarea con ese id.")   
def parametros(p):
     if p != None:
          return True
     else:
        return False          
