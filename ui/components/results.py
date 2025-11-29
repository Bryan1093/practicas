"""
Componente de resultados de búsqueda
"""
import tkinter as tk
from tkinter import ttk, messagebox
from services.search_service import buscar_documentos, buscar_oficios
import config.settings as settings


def crear_resultados_docentes(ventana, on_select, on_double_click):
    """
    Crea el treeview de resultados para docentes
    Args:
        ventana: Ventana o frame padre
        on_select: Callback al seleccionar un item
        on_double_click: Callback al hacer doble click
    Returns:
        Treeview: Widget de resultados
    """
    columnas = ("Universidad", "Programa", "Estudiante", "Nombre")
    
    # Frame contenedor
    frame_contenedor = tk.Frame(ventana, bg="#ecf0f1", relief='flat')
    frame_contenedor.pack(padx=30, pady=10, fill="both", expand=True)
    
    # Frame interno para resultados
    frame_resultados = tk.Frame(frame_contenedor, bg="#ffffff", relief='solid', bd=1)
    frame_resultados.pack(fill="both", expand=True, padx=2, pady=2)
    
    # Scrollbar
    scrollbar = tk.Scrollbar(frame_resultados, orient="vertical", width=14, 
                            bg="#ecf0f1", troughcolor="#ecf0f1", 
                            activebackground="#95a5a6", relief='flat', bd=0)
    scrollbar.pack(side="right", fill="y")
    
    # Treeview
    resultados = ttk.Treeview(frame_resultados, columns=columnas, show="headings", 
                             yscrollcommand=scrollbar.set)
    scrollbar.config(command=resultados.yview)
    resultados.pack(side="left", fill="both", expand=True)
    
    # Configurar columnas
    for col in columnas:
        resultados.heading(col, text=col)
        resultados.column(col, anchor="center", width=250, minwidth=150)
    
    # Colores alternados
    resultados.tag_configure('oddrow', background="#f8f9fa")
    resultados.tag_configure('evenrow', background="#ffffff")
    
    # Eventos
    resultados.bind("<<TreeviewSelect>>", on_select)
    resultados.bind("<Double-1>", on_double_click)
    
    return resultados


def crear_resultados_oficios(ventana, on_select, on_double_click):
    """
    Crea el treeview de resultados para oficios
    Args:
        ventana: Ventana o frame padre
        on_select: Callback al seleccionar un item
        on_double_click: Callback al hacer doble click
    Returns:
        Treeview: Widget de resultados
    """
    columnas = ("Año", "Tipo", "Nombre")
    
    # Frame contenedor
    frame_contenedor = tk.Frame(ventana, bg="#ecf0f1", relief='flat')
    frame_contenedor.pack(padx=30, pady=10, fill="both", expand=True)
    
    # Frame interno para resultados
    frame_resultados = tk.Frame(frame_contenedor, bg="#ffffff", relief='solid', bd=1)
    frame_resultados.pack(fill="both", expand=True, padx=2, pady=2)
    
    # Scrollbar
    scrollbar = tk.Scrollbar(frame_resultados, orient="vertical", width=14, 
                            bg="#ecf0f1", troughcolor="#ecf0f1", 
                            activebackground="#95a5a6", relief='flat', bd=0)
    scrollbar.pack(side="right", fill="y")
    
    # Treeview
    resultados = ttk.Treeview(frame_resultados, columns=columnas, show="headings", 
                             yscrollcommand=scrollbar.set)
    scrollbar.config(command=resultados.yview)
    resultados.pack(side="left", fill="both", expand=True)
    
    # Configurar columnas
    for col in columnas:
        resultados.heading(col, text=col)
        resultados.column(col, anchor="center", width=250)
    
    # Colores alternados
    resultados.tag_configure('oddrow', background="#f8f9fa")
    resultados.tag_configure('evenrow', background="#ffffff")
    
    # Eventos
    resultados.bind("<<TreeviewSelect>>", on_select)
    resultados.bind("<Double-1>", on_double_click)
    
    return resultados


def poblar_resultados_docentes(resultados, etiqueta_resumen, documentos_encontrados):
    """
    Puebla el treeview con resultados de búsqueda de docentes
    Args:
        resultados: Widget Treeview
        etiqueta_resumen: Label de resumen
        documentos_encontrados: Lista de documentos encontrados
    """
    # Limpiar resultados anteriores
    resultados.delete(*resultados.get_children())
    settings.ruta_por_iid.clear()
    
    if not documentos_encontrados:
        messagebox.showinfo("No encontrado", 
                          "No se encontró ningún documento con los filtros aplicados.")
        etiqueta_resumen.config(text="Mostrando 0 documentos.")
        return
    
    # Insertar resultados
    for i, doc in enumerate(documentos_encontrados):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        iid = resultados.insert("", "end", values=(
            doc['universidad'].title(),
            doc['programa'].title(),
            doc['estudiante'].title(),
            doc['nombre'].title()
        ), tags=(tag,))
        settings.ruta_por_iid[iid] = doc['ruta']
    
    etiqueta_resumen.config(text=f"Mostrando {len(documentos_encontrados)} documento(s).")


def poblar_resultados_oficios(resultados, etiqueta_resumen, oficios_encontrados):
    """
    Puebla el treeview con resultados de búsqueda de oficios
    Args:
        resultados: Widget Treeview
        etiqueta_resumen: Label de resumen
        oficios_encontrados: Lista de oficios encontrados
    """
    # Limpiar resultados anteriores
    resultados.delete(*resultados.get_children())
    settings.ruta_por_iid_oficios.clear()
    
    if not oficios_encontrados:
        messagebox.showinfo("No encontrado", 
                          "No se encontró ningún oficio con los filtros aplicados.")
        etiqueta_resumen.config(text="Mostrando 0 oficios.")
        return
    
    # Insertar resultados
    for i, doc in enumerate(oficios_encontrados):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        iid = resultados.insert("", "end", values=(
            doc['anio'],
            doc['tipo'],
            doc['nombre'].title()
        ), tags=(tag,))
        settings.ruta_por_iid_oficios[iid] = doc['ruta']
    
    etiqueta_resumen.config(text=f"Mostrando {len(oficios_encontrados)} oficio(s).")


def crear_botones_docentes(ventana, on_buscar, on_abrir, on_descargar, on_descargar_expediente):
    """
    Crea los botones de acción para docentes
    Args:
        ventana: Ventana o frame padre
        on_buscar: Callback para buscar
        on_abrir: Callback para abrir PDF
        on_descargar: Callback para descargar PDF
        on_descargar_expediente: Callback para descargar expediente
    """
    frame = tk.Frame(ventana, bg="#ecf0f1")
    frame.pack(pady=15)

    ttk.Button(frame, text="🔍 Buscar", command=on_buscar, width=18).grid(row=0, column=0, padx=10)
    ttk.Button(frame, text="📄 Abrir PDF", command=on_abrir, width=18).grid(row=0, column=1, padx=10)
    ttk.Button(frame, text="⬇ Descargar PDF", command=on_descargar, width=18).grid(row=0, column=2, padx=10)
    ttk.Button(frame, text="📦 Descargar Expediente", command=on_descargar_expediente, width=18).grid(row=0, column=3, padx=10)


def crear_botones_oficios(ventana, on_buscar, on_abrir, on_descargar):
    """
    Crea los botones de acción para oficios
    Args:
        ventana: Ventana o frame padre
        on_buscar: Callback para buscar
        on_abrir: Callback para abrir PDF
        on_descargar: Callback para descargar PDF
    """
    frame = tk.Frame(ventana, bg="#ecf0f1")
    frame.pack(pady=15)
    
    ttk.Button(frame, text="🔍 Buscar", command=on_buscar, width=15).grid(row=0, column=0, padx=12)
    ttk.Button(frame, text="📄 Abrir PDF", command=on_abrir, width=15).grid(row=0, column=1, padx=12)
    ttk.Button(frame, text="⬇ Descargar PDF", command=on_descargar, width=15).grid(row=0, column=2, padx=12)
