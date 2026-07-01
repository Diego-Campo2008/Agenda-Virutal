from fastapi import APIRouter
from esquemas.tareas import TareaCrear as TareaC
from esquemas.tareas import TareaActualizar as TareaA
from datetime import date, time
from repositorios import consultas_bd as consulta
router = APIRouter()

@router.get("/tareas",tags=["Ver Todos"])
def ver_todo():
    return consulta.ver_todos()

@router.get("/tareas/busqueda/{id}",tags=["Ver por id"])
def ver_id(id: int | None):
    return consulta.ver_id(id)


@router.post("/tareas/crear",tags=["Nueva Tarea"])
def agregar_tarea(tarea: TareaC):
    tarea_nueva = consulta.agregar_tarea(tarea)
    return tarea_nueva

@router.put("/tareas/actualizar/{id}",tags=["Editar tarea existente"])
def actualizar_tarea (
    id:int,tarea:TareaA):
    return consulta.actualizar_tarea(id, tarea)   

@router.get("/tareas/buscar/",tags=["Buscar tarea por parametros"]) 
def buscar_parametros(fecha: date |None = None , hora: time | None = None, hora_entrega: time | None = None, materia: str | None = None , tipo: str | None = None, estado: str | None = None):
    hora_busqueda = hora or hora_entrega
    return consulta.search_parms(fecha,hora_busqueda,materia,tipo,estado)
   
@router.delete("/tareas/eliminar/{id}",tags=["Eliminar tarea"])
def eliminar(id: int | None):
    return consulta.delet_parms(id)
