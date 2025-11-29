"""
Vista principal del módulo de Docentes
"""
import tkinter as tk
from tkinter import ttk, messagebox
from ui.styles import configurar_estilos
from ui.components.header import crear_encabezado, crear_resumen
from ui.components.filters import (crear_filtros_docentes, crear_entrada_busqueda,
                                   actualizar_universidades, actualizar_programas, 
                                   actualizar_estudiantes)
from ui.components.results import (crear_resultados_docentes, poblar_resultados_docentes,
                                   crear_botones_docentes)
from ui.components.details import (crear_texto_detalles, mostrar_detalles_documento, 
                                   limpiar_detalles)
from services.search_service import buscar_documentos
from services.file_service import (abrir_pdf, descargar_pdf, descargar_expediente,
                                   cargar_documentos)
from ui.views.login_view import limpiar_ventana
import config.settings as settings
from utils.file_utils import resource_path
from PIL import Image, ImageTk


class DocentesView:
    """Vista del módulo de Docentes"""
    
    def __init__(self, ventana, on_volver, on_cerrar_sesion):
        """
        Inicializa la vista de docentes
        Args:
            ventana: Ventana principal
            on_volver: Callback para volver a selección
            on_cerrar_sesion: Callback para cerrar sesión
        """
        self.ventana = ventana
        self.on_volver = on_volver
        self.on_cerrar_sesion = on_cerrar_sesion
        
        # Widgets que necesitamos referenciar
        self.resultados = None
        self.texto_detalles = None
        self.etiqueta_resumen = None
        self.entrada_nombre = None
        self.combo_universidad = None
        self.combo_programa = None
        self.combo_estudiante = None
        self.combo_item_clave = None
        
        self.crear_interfaz()
    
    def crear_interfaz(self):
        """Crea toda la interfaz de la vista de docentes"""
        limpiar_ventana(self.ventana)
        
        # Frame fijo para navegación
        nav_frame = tk.Frame(self.ventana, bg="#f5f7fa")
        nav_frame.pack(fill='x', pady=(10, 0))
        
        # Panel superior con logo, botones y usuario
        top_panel = tk.Frame(nav_frame, bg="#f5f7fa")
        top_panel.pack(fill='x', padx=20, pady=5)
        
        # Logo
        try:
            ruta_imagen = resource_path("imagenes/logouce.png")
            imagen_logo = Image.open(ruta_imagen)
            imagen_logo = imagen_logo.resize((60, 60), Image.LANCZOS)
            self.logo_img = ImageTk.PhotoImage(imagen_logo)
            logo_label = tk.Label(top_panel, image=self.logo_img, bg="#f5f7fa")
            logo_label.pack(side='left', padx=(0, 15))
        except Exception as e:
            print("No se pudo cargar el logo:", e)
        
        # Botón de volver
        btn_volver = tk.Button(
            top_panel,
            text="← Volver a selección",
            command=self.on_volver,
            font=("Segoe UI", 12, "bold"),
            bg="#3498db",
            fg="white",
            relief="flat",
            bd=0,
            padx=15,
            pady=6,
            cursor="hand2",
            activebackground="#2980b9",
            activeforeground="white"
        )
        btn_volver.pack(side='left', padx=(0, 10))
        
        # Botón de sincronización
        btn_sincro = tk.Button(
            top_panel,
            text="🔄 Sincronizar",
            command=self._cargar_documentos,
            font=("Segoe UI", 12, "bold"),
            bg="#f39c12",
            fg="white",
            relief="flat",
            bd=0,
            padx=15,
            pady=6,
            cursor="hand2",
            activebackground="#e67e22",
            activeforeground="white"
        )
        btn_sincro.pack(side='left', padx=(0, 10))
        
        # Espaciador
        tk.Label(top_panel, text="", bg="#f5f7fa").pack(side='left', expand=True)
        
        # Información de usuario
        user_info = tk.Frame(top_panel, bg="#f5f7fa")
        user_info.pack(side='right')
        
        tk.Label(
            user_info,
            text=f"Usuario: {settings.nombre_usuario_actual}",
            font=("Segoe UI", 12),
            bg="#f5f7fa",
            fg="#6c757d"
        ).pack(side='top', anchor='e')
        
        # Botón de cierre de sesión
        btn_cerrar = tk.Button(
            user_info,
            text="Cerrar sesión",
            command=self.on_cerrar_sesion,
            font=("Segoe UI", 11),
            bg="#e74c3c",
            fg="white",
            relief="flat",
            bd=0,
            padx=12,
            pady=4,
            cursor="hand2",
            activebackground="#c0392b",
            activeforeground="white"
        )
        btn_cerrar.pack(side='top', anchor='e', pady=(5, 0))
        
        # Canvas y Scrollbar para hacer toda la página scrollable
        canvas_frame = tk.Frame(self.ventana, bg="#f5f7fa")
        canvas_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        canvas = tk.Canvas(canvas_frame, bg="#f5f7fa", highlightthickness=0)
        scrollbar_page = tk.Scrollbar(canvas_frame, orient="vertical", 
                                     command=canvas.yview, width=16)
        scrollbar_page.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        canvas.configure(yscrollcommand=scrollbar_page.set)
        
        # Frame interno scrollable
        scrollable_frame = tk.Frame(canvas, bg="#f5f7fa")
        canvas_window = canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        
        # Configurar scroll region
        def configurar_scroll_region(event=None):
            canvas.configure(scrollregion=canvas.bbox("all"))
        
        scrollable_frame.bind("<Configure>", configurar_scroll_region)
        
        # Ajustar ancho
        def ajustar_ancho(event):
            canvas.itemconfig(canvas_window, width=event.width)
        
        canvas.bind("<Configure>", ajustar_ancho)
        
        # Scroll con rueda del mouse
        def _on_mousewheel(event):
            canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        canvas.bind_all("<MouseWheel>", _on_mousewheel)
        
        # Configurar ventana
        self.ventana.title("Buscador de Doctorados - Docentes")
        self.ventana.state('zoomed')
        self.ventana.configure(bg="#f5f7fa")
        
        # Cargar documentos
        self._cargar_documentos()
        
        # Crear componentes en el frame scrollable
        configurar_estilos()
        
        # Contenedor principal para el contenido
        main_content = tk.Frame(scrollable_frame, bg="#ffffff", relief='raised', bd=2)
        main_content.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Encabezado profesional
        header_frame = tk.Frame(main_content, bg="#ffffff")
        header_frame.pack(fill='x', padx=20, pady=(20, 10))
        
        tk.Label(
            header_frame,
            text="BUSCADOR DE DOCTORADOS",
            font=("Segoe UI Bold", 28),
            bg="#ffffff",
            fg="#2c3e50"
        ).pack(anchor='w')
        
        # Resumen
        self.etiqueta_resumen = tk.Label(
            main_content,
            text="",
            font=("Segoe UI", 12),
            bg="#f8f9fa",
            fg="#6c757d",
            relief='solid',
            bd=1,
            padx=10,
            pady=8
        )
        self.etiqueta_resumen.pack(fill='x', padx=20, pady=(0, 15))
        
        # Panel de filtros
        filtros_frame = tk.Frame(main_content, bg="#ffffff")
        filtros_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        # Título de filtros
        tk.Label(
            filtros_frame,
            text="FILTROS DE BÚSQUEDA",
            font=("Segoe UI Bold", 16),
            bg="#ffffff",
            fg="#2c3e50"
        ).pack(anchor='w', pady=(0, 10))
        
        # Filtros
        self.combo_universidad, self.combo_programa, self.combo_estudiante, self.combo_item_clave = \
            crear_filtros_docentes(filtros_frame)
        
        # Entrada de búsqueda
        self.entrada_nombre = crear_entrada_busqueda(filtros_frame, 
                                                     "Filtrar por nombre del docente:")
        
        # Botones de acción
        botones_frame = tk.Frame(main_content, bg="#ffffff")
        botones_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        crear_botones_docentes(botones_frame, self.buscar, self.abrir_pdf_handler,
                              self.descargar_pdf_handler, self.descargar_expediente_handler)
        
        # Separador
        separador = tk.Frame(main_content, height=2, bg="#e9ecef", bd=0)
        separador.pack(fill='x', padx=20, pady=(15, 15))
        
        # Resultados y detalles
        content_split = tk.Frame(main_content, bg="#ffffff")
        content_split.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        # Panel izquierdo - Resultados
        resultados_frame = tk.Frame(content_split, bg="#ffffff")
        resultados_frame.pack(side='left', fill='both', expand=True, padx=(0, 5))
        
        # Título de resultados
        tk.Label(
            resultados_frame,
            text="RESULTADOS",
            font=("Segoe UI Bold", 16),
            bg="#ffffff",
            fg="#2c3e50"
        ).pack(anchor='w', pady=(0, 10))
        
        self.resultados = crear_resultados_docentes(resultados_frame, 
                                                    self.on_select_result,
                                                    self.on_double_click)
        
        # Panel derecho - Detalles
        detalles_frame = tk.Frame(content_split, bg="#ffffff")
        detalles_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        # Título de detalles
        tk.Label(
            detalles_frame,
            text="DETALLES",
            font=("Segoe UI Bold", 16),
            bg="#ffffff",
            fg="#2c3e50"
        ).pack(anchor='w', pady=(0, 10))
        
        self.texto_detalles = crear_texto_detalles(detalles_frame)
        
        # Configurar el grid weight para distribución equilibrada
        main_content.columnconfigure(0, weight=1)
        main_content.rowconfigure(0, weight=1)
        content_split.columnconfigure(0, weight=1)
        content_split.columnconfigure(1, weight=1)
        content_split.rowconfigure(0, weight=1)
        resultados_frame.columnconfigure(0, weight=1)
        resultados_frame.rowconfigure(0, weight=1)
        detalles_frame.columnconfigure(0, weight=1)
        detalles_frame.rowconfigure(0, weight=1)
        
        # Inicializar filtros
        actualizar_universidades(self.combo_universidad, self.combo_programa, 
                                self.combo_estudiante)
        self.combo_programa.bind("<<ComboboxSelected>>", 
                                lambda e: actualizar_estudiantes(self.combo_universidad,
                                                                self.combo_programa,
                                                                self.combo_estudiante))
        self.combo_estudiante.bind("<<ComboboxSelected>>", lambda e: None)
        
        # Items clave
        self.combo_item_clave['values'] = ['(Todos)'] + list(settings.items_clave.keys())
        self.combo_item_clave.set('(Todos)')
        
        # Mensaje si no hay rutas
        if not settings.ruta_doctorados and not settings.ruta_doctorados2:
            self.etiqueta_resumen.config(
                text="No se encontró ninguna ruta de doctorados. No hay documentos cargados.")
    
    def _cargar_documentos(self):
        """Carga los documentos desde las rutas configuradas"""
        settings.documentos_drive = []
        docs_cargados = 0
        
        print("\n[CARGA] Iniciando carga de documentos...")
        
        if settings.ruta_doctorados:
            docs1 = cargar_documentos(settings.ruta_doctorados)
            settings.documentos_drive.extend(docs1)
            docs_cargados += len(docs1)
            print(f"[CARGA] Documentos desde ruta_doctorados: {len(docs1)}")
        
        if settings.ruta_doctorados2:
            docs2 = cargar_documentos(settings.ruta_doctorados2)
            settings.documentos_drive.extend(docs2)
            docs_cargados += len(docs2)
            print(f"[CARGA] Documentos desde ruta_doctorados2: {len(docs2)}")
        
        print(f"[CARGA] TOTAL documentos cargados: {docs_cargados}\n")
        
        # Actualizar resumen con información de carga
        if hasattr(self, 'etiqueta_resumen') and self.etiqueta_resumen:
            mensaje = f"✓ {docs_cargados} documentos cargados desde Google Drive"
            self.etiqueta_resumen.config(text=mensaje)
        
        # Mostrar mensaje de éxito
        messagebox.showinfo("Sincronización", 
                           f"¡Documentos cargados exitosamente!\n\n"
                           f"Total: {docs_cargados} documentos")
    
    def buscar(self):
        """Ejecuta la búsqueda de documentos"""
        filtro_u = self.combo_universidad.get()
        filtro_p = self.combo_programa.get()
        filtro_e = self.combo_estudiante.get()
        filtro_nombre = self.entrada_nombre.get().strip().lower()
        filtro_item = self.combo_item_clave.get()
        
        encontrados = buscar_documentos(filtro_u, filtro_p, filtro_e, filtro_nombre, filtro_item)
        poblar_resultados_docentes(self.resultados, self.etiqueta_resumen, encontrados)
        limpiar_detalles(self.texto_detalles)
    
    def on_select_result(self, event):
        """Maneja la selección de un resultado"""
        item = self.resultados.focus()
        if item and item in settings.ruta_por_iid:
            ruta = settings.ruta_por_iid[item]
            mostrar_detalles_documento(self.texto_detalles, ruta)
        else:
            limpiar_detalles(self.texto_detalles)
    
    def on_double_click(self, event):
        """Maneja el doble click en un resultado"""
        self.abrir_pdf_handler()
    
    def abrir_pdf_handler(self):
        """Abre el PDF seleccionado"""
        item = self.resultados.focus()
        if item and item in settings.ruta_por_iid:
            ruta = settings.ruta_por_iid[item]
            abrir_pdf(ruta)
        else:
            messagebox.showwarning("Selecciona algo", "Debes seleccionar un resultado.")
    
    def descargar_pdf_handler(self):
        """Descarga el PDF seleccionado"""
        item = self.resultados.focus()
        if item and item in settings.ruta_por_iid:
            ruta = settings.ruta_por_iid[item]
            descargar_pdf(ruta)
        else:
            messagebox.showwarning("Selecciona algo", "Debes seleccionar un resultado.")
    
    def descargar_expediente_handler(self):
        """Descarga el expediente completo del estudiante"""
        item = self.resultados.focus()
        if item and item in settings.ruta_por_iid:
            ruta = settings.ruta_por_iid[item]
            descargar_expediente(ruta)
        else:
            messagebox.showwarning("Selecciona algo", 
                                 "Debes seleccionar un resultado para descargar el expediente.")


def mostrar_docentes(ventana, on_volver, on_cerrar_sesion):
    """
    Función helper para mostrar la vista de docentes
    Args:
        ventana: Ventana principal
        on_volver: Callback para volver
        on_cerrar_sesion: Callback para cerrar sesión
    """
    DocentesView(ventana, on_volver, on_cerrar_sesion)