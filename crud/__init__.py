# :: create ::
from .create import agregar_producto
# :: read ::
from .read import listar_productos
# :: update ::
from .update import actualizar_stock
from .update import actualizar_precio
# :: delete ::
from .delete import eliminar_producto

__all__ = [
    'agregar_producto',
    'listar_productos',
    'actualizar_stock',
    'actualizar_precio',
    'eliminar_producto'
]