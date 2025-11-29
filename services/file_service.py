"""
Servicio de operaciones con archivos y documentos
"""
import os
import shutil
import zipfile
from tkinter import messagebox
import config.settings as settings


def cargar_documentos(ruta):
    """
    Carga todos los documentos PDF de una ruta dada
    Args:
        ruta: Ruta del directorio a escanear
    Returns:
        list: Lista de diccionarios con información de documentos
    """
    if not ruta:
        return []
    
    documentos = []
    for carpeta, _, archivos in os.walk(ruta):
        for archivo in archivos:
            if archivo.lower().endswith('.pdf'):
                ruta_completa = os.path.join(carpeta, archivo)
                nombre_archivo = archivo.replace('.pdf', '').replace('_', ' ').lower()

                partes_ruta = os.path.relpath(ruta_completa, ruta).split(os.sep)
                universidad = partes_ruta[0] if len(partes_ruta) > 0 else ''
                programa = partes_ruta[1] if len(partes_ruta) > 1 else ''
                estudiante = partes_ruta[2] if len(partes_ruta) > 2 else ''

                documentos.append({
                    'universidad': universidad,
                    'programa': programa,
                    'estudiante': estudiante,
                    'nombre': nombre_archivo,
                    'ruta': ruta_completa
                })
    
    return documentos


def cargar_documentos_oficios(ruta):
    """
    Carga todos los oficios PDF de una ruta dada
    Args:
        ruta: Ruta del directorio de oficios
    Returns:
        list: Lista de diccionarios con información de oficios
    """
    if not ruta:
        return []
    
    documentos = []
    for carpeta, _, archivos in os.walk(ruta):
        for archivo in archivos:
            if archivo.lower().endswith('.pdf'):
                ruta_completa = os.path.join(carpeta, archivo)
                partes_ruta = os.path.relpath(ruta_completa, ruta).split(os.sep)
                
                if len(partes_ruta) >= 4:
                    anio = partes_ruta[0]
                    periodo = partes_ruta[1]
                    tipo = partes_ruta[2]
                else:
                    anio = periodo = tipo = ''
                
                nombre_archivo = archivo.replace('.pdf', '').replace('_', ' ').lower()
                documentos.append({
                    'anio': anio,
                    'periodo': periodo,
                    'tipo': tipo,
                    'nombre': nombre_archivo,
                    'ruta': ruta_completa
                })
    
    return documentos


def abrir_pdf(ruta):
    """
    Abre un archivo PDF con la aplicación predeterminada
    Args:
        ruta: Ruta del archivo PDF
    """
    try:
        os.startfile(ruta)
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo abrir el archivo:\n{e}")


def abrir_carpeta(ruta_archivo):
    """
    Abre la carpeta que contiene un archivo
    Args:
        ruta_archivo: Ruta del archivo
    """
    import subprocess
    import sys
    
    carpeta = os.path.dirname(ruta_archivo)
    try:
        if os.name == 'nt':
            os.startfile(carpeta)
        elif os.name == 'posix':
            subprocess.Popen(['open' if sys.platform == 'darwin' else 'xdg-open', carpeta])
        else:
            messagebox.showwarning("No soportado", 
                                 "No se puede abrir la carpeta en este sistema.")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo abrir la carpeta:\n{e}")


def descargar_pdf(ruta_origen):
    """
    Descarga una copia del PDF al escritorio del usuario
    Args:
        ruta_origen: Ruta del archivo PDF original
    """
    try:
        # Obtener la ruta del escritorio
        escritorio = os.path.join(os.path.expanduser('~'), 'Desktop')
        if not os.path.exists(escritorio):
            escritorio = os.path.join(os.path.expanduser('~'), 'Escritorio')
        
        # Obtener nombre del archivo
        nombre_archivo = os.path.basename(ruta_origen)
        ruta_destino = os.path.join(escritorio, nombre_archivo)
        
        # Si ya existe, agregar número
        contador = 1
        nombre_base, extension = os.path.splitext(nombre_archivo)
        while os.path.exists(ruta_destino):
            nuevo_nombre = f"{nombre_base}_{contador}{extension}"
            ruta_destino = os.path.join(escritorio, nuevo_nombre)
            contador += 1
        
        # Copiar archivo
        shutil.copy2(ruta_origen, ruta_destino)
        messagebox.showinfo("Éxito", f"Archivo descargado en:\n{ruta_destino}")
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo descargar el archivo:\n{e}")


def descargar_expediente(ruta_pdf):
    """
    Descarga toda la carpeta del estudiante como un archivo .zip
    Args:
        ruta_pdf: Ruta de un PDF del estudiante
    """
    # La carpeta del estudiante es el directorio padre del PDF
    carpeta_estudiante = os.path.dirname(ruta_pdf)
    nombre_estudiante = os.path.basename(carpeta_estudiante)
    
    try:
        # Obtener la ruta del escritorio
        escritorio = os.path.join(os.path.expanduser('~'), 'Desktop')
        if not os.path.exists(escritorio):
            escritorio = os.path.join(os.path.expanduser('~'), 'Escritorio')
        
        # Crear nombre del archivo zip
        nombre_zip = f"Expediente_{nombre_estudiante}.zip"
        ruta_zip = os.path.join(escritorio, nombre_zip)
        
        # Si ya existe, agregar número
        contador = 1
        while os.path.exists(ruta_zip):
            nombre_zip = f"Expediente_{nombre_estudiante}_{contador}.zip"
            ruta_zip = os.path.join(escritorio, nombre_zip)
            contador += 1
        
        # Crear el archivo zip
        with zipfile.ZipFile(ruta_zip, 'w', zipfile.ZIP_DEFLATED) as zipf:
            # Recorrer todos los archivos en la carpeta del estudiante
            archivos_agregados = 0
            for archivo in os.listdir(carpeta_estudiante):
                ruta_archivo = os.path.join(carpeta_estudiante, archivo)
                if os.path.isfile(ruta_archivo):
                    # Agregar archivo al zip con solo su nombre (sin la ruta completa)
                    zipf.write(ruta_archivo, archivo)
                    archivos_agregados += 1
        
        if archivos_agregados > 0:
            messagebox.showinfo("Éxito", 
                f"Expediente descargado exitosamente:\n{ruta_zip}\n\n"
                f"Archivos incluidos: {archivos_agregados}")
        else:
            messagebox.showwarning("Carpeta vacía", 
                "La carpeta del estudiante no contiene archivos.")
            # Eliminar el zip vacío
            if os.path.exists(ruta_zip):
                os.remove(ruta_zip)
    
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo crear el expediente:\n{e}")


def sincronizar_drive(ruta_doctorados, ruta_doctorados2):
    """
    Sincroniza los documentos desde Google Drive
    Args:
        ruta_doctorados: Primera ruta de doctorados
        ruta_doctorados2: Segunda ruta de doctorados
    Returns:
        list: Lista de documentos cargados
    """
    if not ruta_doctorados and not ruta_doctorados2:
        messagebox.showinfo("Sincronización", 
                          "No se encontró ninguna ruta de doctorados. No hay documentos cargados.")
        return []
    
    documentos = []
    if ruta_doctorados:
        documentos.extend(cargar_documentos(ruta_doctorados))
    if ruta_doctorados2:
        documentos.extend(cargar_documentos(ruta_doctorados2))
    
    messagebox.showinfo("Sincronización", 
                       "¡Sincronización completada! Los documentos han sido actualizados.")
    return documentos
