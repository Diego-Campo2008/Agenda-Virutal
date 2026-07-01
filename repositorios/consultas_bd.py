from modelos.bd import Tareas
from esquemas.tareas import TareaActualizar
from modelos.bd import SessionLocal as Sesion
from servicios import validaciones as v
def diccinario(tarea: Tareas):
    return{
        "Id" : tarea.id,
        "Nombre" : tarea.nombre,
        "Materia" : tarea.materia,
        "Tipo" : tarea.tipo,
        "Fecha" : tarea.fecha_de_entrega,
        "Hora_entrega" : tarea.hora_entrega,
        "Tiempo" : tarea.tiempo,
        "Descripcion" : tarea.descripcion,
        "Estado" : tarea.estado
    }
def ver_todos():
    with Sesion() as session:
        tareas = session.query(Tareas).all()
        data = []
        for tarea in tareas:
            data.append(diccinario(tarea))
        if v.ver_todos(data):
            return data
        print("Funciono la validacion")
def ver_id(id:int) -> Tareas:
    with Sesion() as sesion:
        tarea = sesion.query(Tareas).filter(Tareas.id == id).first()
        if v.ver_id(tarea):
            return diccinario(tarea)

def agregar_tarea(tarea:Tareas):
    with Sesion() as session:
        tarea_nueva = Tareas(nombre=v.cambio_formato_nombre(tarea.nombre),
                             materia=v.cambio_formato_nombre(tarea.materia),
                             tipo = tarea.tipo,
                             fecha_de_entrega = tarea.fecha_entrega,
                             hora_entrega = tarea.hora_entrega,
                             tiempo = tarea.tiempo,
                             descripcion = tarea.descripcion,
                             estado = tarea.estado)

        session.add(tarea_nueva)
        session.commit()
        session.refresh(tarea_nueva)
        return diccinario(tarea_nueva)

def actualizar_tarea(id: int ,tarea_parametros:TareaActualizar):
    with Sesion() as session:
        actual_task = session.query(Tareas).filter(Tareas.id == id).first()
        if v.ver_id(actual_task):
            campos = {
                "nombre": tarea_parametros.nombre,
                "materia": tarea_parametros.materia,
                "tipo": tarea_parametros.tipo,
                "fecha_de_entrega": tarea_parametros.fecha_entrega,
                "hora_entrega": tarea_parametros.hora_entrega,
                "tiempo": tarea_parametros.tiempo,
                "descripcion": tarea_parametros.descripcion,
                "estado": tarea_parametros.estado
            }

            for campo , valor in campos.items():
                if valor is not None:
                    setattr(actual_task,campo,valor)
            session.commit()
            session.refresh(actual_task)
            return diccinario(actual_task)

def search_parms(fecha:str ,hora:str ,materia:str, tipo:str, estado:str):
    with Sesion() as sesion:
        tarea = sesion.query(Tareas)
        if v.parametros(fecha):
            tarea = tarea.filter(Tareas.fecha_de_entrega == fecha)
        if v.parametros(hora):
            tarea = tarea.filter(Tareas.hora_entrega == hora)
        if v.parametros(materia):
            tarea = tarea.filter(Tareas.materia == materia)
        if v.parametros(tipo):
            tarea =tarea.filter(Tareas.tipo == tipo)
        if v.parametros(estado):
            tarea = tarea.filter(Tareas.estado == estado)
        resultados = tarea.all()
        return [diccinario(t) for t in resultados]

def delet_parms(id:int):
    with Sesion() as sesion:
        tarea_existente = sesion.query(Tareas).filter(Tareas.id == id).first()
        sesion.delete(tarea_existente) 
        sesion.commit()
        return diccinario(tarea_existente)
 
