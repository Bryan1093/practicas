"""
Componentes de filtros para búsqueda
"""
import tkinter as tk
from tkinter import ttk
from services.search_service import (obtener_programas_filtrados, 
                                     obtener_estudiantes_filtrados,
                                     obtener_tipos_oficios_filtrados)
from utils.path_utils import obtener_todas_universidades_combinadas
import config.settings as settings


def crear_filtros_docentes(ventana):
    """
    Crea los filtros para búsqueda de docentes
    Args:
        ventana: Ventana o frame padre
    Returns:
        tuple: (combo_universidad, combo_programa, combo_estudiante, combo_item_clave)
    """
    frame = tk.Frame(ventana, bg="#ecf0f1", relief='flat')
    frame.pack(pady=15, padx=30)
    
    def crear_etiqueta(texto, fila, columna):
        tk.Label(frame, text=texto, font=('Segoe UI', 10, 'bold'), 
                bg="#ecf0f1", fg="#2c3e50").grid(row=fila, column=columna, 
                                                 padx=8, pady=5, sticky='e')

    # Universidad
    crear_etiqueta("Universidad:", 0, 0)
    combo_universidad = ttk.Combobox(frame, width=22, state="readonly", font=('Segoe UI', 10))
    combo_universidad.grid(row=0, column=1, padx=8, pady=5)

    # Programa
    crear_etiqueta("Programa:", 0, 2)
    combo_programa = ttk.Combobox(frame, width=22, state="readonly", font=('Segoe UI', 10))
    combo_programa.grid(row=0, column=3, padx=8, pady=5)

    # Estudiante
    crear_etiqueta("Estudiante:", 0, 4)
    combo_estudiante = ttk.Combobox(frame, width=22, state="readonly", font=('Segoe UI', 10))
    combo_estudiante.grid(row=0, column=5, padx=8, pady=5)

    # Ítem Clave
    crear_etiqueta("Ítem Clave:", 0, 6)
    combo_item_clave = ttk.Combobox(frame, width=22, state="readonly", font=('Segoe UI', 10))
    combo_item_clave.grid(row=0, column=7, padx=8, pady=5)

    return combo_universidad, combo_programa, combo_estudiante, combo_item_clave


def crear_filtros_oficios(ventana):
    """
    Crea los filtros para búsqueda de oficios
    Args:
        ventana: Ventana o frame padre
    Returns:
        tuple: (combo_anio_oficio, combo_tipo_oficio)
    """
    frame = tk.Frame(ventana, bg="#ecf0f1", relief='flat')
    frame.pack(pady=15, padx=30)
    
    def crear_etiqueta(texto, fila, columna):
        tk.Label(frame, text=texto, font=('Segoe UI', 10, 'bold'), 
                bg="#ecf0f1", fg="#2c3e50").grid(row=fila, column=columna, 
                                                 padx=8, pady=5, sticky='e')
    
    # Año
    crear_etiqueta("Año:", 0, 0)
    combo_anio_oficio = ttk.Combobox(frame, width=18, state="readonly", font=('Segoe UI', 10))
    combo_anio_oficio.grid(row=0, column=1, padx=8, pady=5)
    
    # Tipo
    crear_etiqueta("Tipo:", 0, 2)
    combo_tipo_oficio = ttk.Combobox(frame, width=18, state="readonly", font=('Segoe UI', 10))
    combo_tipo_oficio.grid(row=0, column=3, padx=8, pady=5)
    
    return combo_anio_oficio, combo_tipo_oficio


def actualizar_universidades(combo_universidad, combo_programa, combo_estudiante):
    """
    Actualiza el combo de universidades
    Args:
        combo_universidad: Combobox de universidad
        combo_programa: Combobox de programa
        combo_estudiante: Combobox de estudiante
    """
    universidades = obtener_todas_universidades_combinadas(
        settings.ruta_doctorados, settings.ruta_doctorados2)
    settings.universidades_lista = universidades
    combo_universidad['values'] = ['(Todos)'] + universidades
    combo_universidad.set('(Todos)')
    actualizar_programas(combo_universidad, combo_programa, combo_estudiante)


def actualizar_programas(combo_universidad, combo_programa, combo_estudiante):
    """
    Actualiza el combo de programas según la universidad seleccionada
    Args:
        combo_universidad: Combobox de universidad
        combo_programa: Combobox de programa
        combo_estudiante: Combobox de estudiante
    """
    u = combo_universidad.get()
    programas = obtener_programas_filtrados(u)
    combo_programa['values'] = ['(Todos)'] + programas
    combo_programa.set('(Todos)')
    actualizar_estudiantes(combo_universidad, combo_programa, combo_estudiante)


def actualizar_estudiantes(combo_universidad, combo_programa, combo_estudiante):
    """
    Actualiza el combo de estudiantes según universidad y programa
    Args:
        combo_universidad: Combobox de universidad
        combo_programa: Combobox de programa
        combo_estudiante: Combobox de estudiante
    """
    u = combo_universidad.get()
    p = combo_programa.get()
    estudiantes = obtener_estudiantes_filtrados(u, p)
    combo_estudiante['values'] = ['(Todos)'] + estudiantes
    combo_estudiante.set('(Todos)')


def actualizar_anios_oficios(combo_anio, combo_tipo):
    """
    Actualiza el combo de años de oficios
    Args:
        combo_anio: Combobox de año
        combo_tipo: Combobox de tipo
    """
    if settings.estructura_oficios:
        anios = sorted(settings.estructura_oficios.keys())
    else:
        anios = []
    combo_anio['values'] = ['(Todos)'] + anios
    combo_anio.set('(Todos)')
    actualizar_tipo_oficios(combo_anio, combo_tipo)


def actualizar_tipo_oficios(combo_anio, combo_tipo):
    """
    Actualiza el combo de tipos de oficios según el año
    Args:
        combo_anio: Combobox de año
        combo_tipo: Combobox de tipo
    """
    anio = combo_anio.get()
    tipos = obtener_tipos_oficios_filtrados(anio, settings.estructura_oficios)
    combo_tipo['values'] = ['(Todos)'] + tipos
    combo_tipo.set('(Todos)')


def crear_entrada_busqueda(ventana, texto_placeholder, ancho=80):
    """
    Crea un campo de entrada para búsqueda
    Args:
        ventana: Ventana o frame padre
        texto_placeholder: Texto del placeholder
        ancho: Ancho del campo de entrada
    Returns:
        Entry: Campo de entrada
    """
    frame_entrada = tk.Frame(ventana, bg="#ecf0f1")
    frame_entrada.pack(pady=(5, 10), padx=30)
    
    tk.Label(frame_entrada, text=f"🔍 {texto_placeholder}", 
            font=("Segoe UI", 10, 'bold'), bg="#ecf0f1", fg="#2c3e50").pack(pady=(0, 5))
    
    entrada = tk.Entry(frame_entrada, width=ancho, font=("Segoe UI", 11), 
                      relief="solid", bd=1, bg="white", fg="#2c3e50")
    entrada.pack(pady=5)
    entrada.insert(0, "")
    
    return entrada
