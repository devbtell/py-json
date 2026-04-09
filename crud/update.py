# :: update ::
from handler import cargar_datos, guardar_datos

def actualizar_stock(id: str, new_stock: int):
    data = cargar_datos()

    if id in data:
        data[id]['stock'] = new_stock
        guardar_datos(data)
        return True
    return False

def actualizar_precio(id: str, new_precio: float):
    data = cargar_datos()

    if id in data:
        data[id]['precio'] = new_precio
        guardar_datos(data)
        return True
    return False