# :: create ::
from handler import cargar_datos, guardar_datos

def auto_id(data):
    num = [int(k[1:]) for k in data.keys()]
    new_num = max(num) + 1
    return f"P{new_num:03d}"

def agregar_producto(nombre: str, precio: float, stock: int):
    data = cargar_datos()
    id = auto_id(data)

    data[id] = {'nombre': nombre, 'precio': precio, 'stock': stock}
    guardar_datos(data)
    return id