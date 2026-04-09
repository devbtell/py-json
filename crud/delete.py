# :: delete ::
from handler import cargar_datos, guardar_datos

def eliminar_producto(id):
    data = cargar_datos()

    if id in data:
        del data[id]
        guardar_datos(data)
        return True
    return False