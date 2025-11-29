"""
Servicio de búsqueda de documentos y oficios
"""
from tkinter import messagebox
import config.settings as settings


def buscar_documentos(filtro_u, filtro_p, filtro_e, filtro_nombre, filtro_item):
    """
    Busca documentos según los filtros aplicados
    Args:
        filtro_u: Filtro de universidad
        filtro_p: Filtro de programa
        filtro_e: Filtro de estudiante
        filtro_nombre: Filtro de nombre de documento
        filtro_item: Filtro de item clave
    Returns:
        list: Lista de documentos encontrados
    """
    encontrados = []
    
    for d in settings.documentos_drive:
        if (filtro_u == '(Todos)' or d['universidad'] == filtro_u) and \
           (filtro_p == '(Todos)' or d['programa'] == filtro_p) and \
           (filtro_e == '(Todos)' or d['estudiante'] == filtro_e) and \
           (filtro_nombre in d['nombre']):
            
            if filtro_item == '(Todos)':
                encontrados.append(d)
            else:
                alias_list = settings.items_clave.get(filtro_item, [])
                if any(alias.lower() in d['nombre'] for alias in alias_list):
                    encontrados.append(d)
    
    return encontrados


def buscar_oficios(filtro_anio, filtro_tipo, filtro_nombre):
    """
    Busca oficios según los filtros aplicados
    Args:
        filtro_anio: Filtro de año
        filtro_tipo: Filtro de tipo de oficio
        filtro_nombre: Filtro de nombre de oficio
    Returns:
        list: Lista de oficios encontrados
    """
    docs = settings.documentos_oficios
    
    if filtro_anio != '(Todos)':
        docs = [doc for doc in docs if doc['anio'] == filtro_anio]
    
    if filtro_tipo != '(Todos)':
        docs = [doc for doc in docs if doc['tipo'] == filtro_tipo]
    
    if filtro_nombre:
        docs = [doc for doc in docs if filtro_nombre in doc['nombre']]
    
    return docs


def obtener_programas_filtrados(universidad):
    """
    Obtiene programas filtrados por universidad
    Args:
        universidad: Nombre de la universidad o '(Todos)'
    Returns:
        list: Lista ordenada de programas
    """
    if universidad == '(Todos)':
        programas = sorted(set(doc['programa'] for doc in settings.documentos_drive))
    else:
        programas = sorted(set(doc['programa'] for doc in settings.documentos_drive 
                             if doc['universidad'] == universidad))
    return programas


def obtener_estudiantes_filtrados(universidad, programa):
    """
    Obtiene estudiantes filtrados por universidad y programa
    Args:
        universidad: Nombre de la universidad o '(Todos)'
        programa: Nombre del programa o '(Todos)'
    Returns:
        list: Lista ordenada de estudiantes
    """
    estudiantes = set()
    for doc in settings.documentos_drive:
        if (universidad == '(Todos)' or doc['universidad'] == universidad) and \
           (programa == '(Todos)' or doc['programa'] == programa):
            estudiantes.add(doc['estudiante'])
    return sorted(estudiantes)


def obtener_tipos_oficios_filtrados(anio, estructura_oficios):
    """
    Obtiene tipos de oficios filtrados por año
    Args:
        anio: Año seleccionado o '(Todos)'
        estructura_oficios: Estructura de oficios
    Returns:
        list: Lista ordenada de tipos de oficios
    """
    tipos = set()
    if estructura_oficios:
        if anio != '(Todos)':
            for tipos_periodo in estructura_oficios.get(anio, {}).values():
                tipos.update(tipos_periodo)
        else:
            for anio_val in estructura_oficios.values():
                for tipos_periodo in anio_val.values():
                    tipos.update(tipos_periodo)
    return sorted(tipos)
