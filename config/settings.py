"""
Configuración global de la aplicación
Contiene constantes, rutas y variables de estado global
"""

# Variables globales de estado
documentos_drive = []
ruta_por_iid = {}
nombre_usuario_actual = ""

# Variables globales de UI
logo_img_global = None
login_logo_img_global = None

# Rutas de Drive (se inicializan al arrancar)
ruta_doctorados = None
ruta_oficios = None
ruta_doctorados2 = None

# Diccionario de items clave para clasificación de documentos
items_clave = {
    "1. Hoja de Vida": ["h.vida"],
    "2. Contrato de Beca o Licencia": ["c.beca", "c.licencia"],
    "3. Aval de Facultad": ["avalfacultad"],
    "4. Acción Personal": ["acciónpersonal"],
    "5. Cédula y Papeleta de Votación": ["cédulaypapeleta"],
    "6. Pasaporte": ["pasaporte"],
    "7. Declaración Juramentada": ["declaraciónjuramentada"],
    "8. Solicitud de Pedido al Rectorado": ["solicitudpedidorectorado"],
    "9. Carta de Admisión de la Universidad": ["cartaadmisiónuniversidad"],
    "10. Certificado de Cuenta Bancaria": ["certificadobancario"],
    "11. Matrícula": ["matrícula"],
    "12. Certificado de Aprobación Tesis": ["certificadoaprobación"],
    "13. Reporte de Notas Semestrales": ["reportenotas"],
    "14. Línea de Investigación y Plan de Tesis": ["lineamientoinvestigacióntesis"],
    "15. Informe de Avance de Tesis Emitido por el Tutor": ["informeavance"],
    "16. Correspondencia": ["correspondencia"],
    "17. Registro de Títulos SENESCYT": ["registrosenescyt"],
    "18. Adenda": ["adenda"],
    "19. Oficios": ["oficio"]
}

# Variables globales para oficios
estructura_oficios = None
documentos_oficios = []
ruta_por_iid_oficios = {}

# Lista de universidades
universidades_lista = []
