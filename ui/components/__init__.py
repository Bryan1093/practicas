"""
Componentes reutilizables de UI para AppBuscador

Componentes modulares que pueden ser usados en diferentes vistas:
- header: Encabezado con logo y botones
- filters: Filtros de búsqueda
- results: Treeview de resultados
- details: Panel de detalles de documentos
"""

from . import header
from . import filters
from . import results
from . import details

__all__ = ['header', 'filters', 'results', 'details']

