# :: read ::
from handler import cargar_datos

def listar_productos():
    data = cargar_datos()

    print(f"{'ID':<6} | {'Nombre':^20} | {'Precio':^10} | {'Stock':^6}")
    print("-" * 50)
    for id, item in data.items():
        print(f"{id:<6} | {item['nombre']:^20} | {item['precio']:>8.2f}€ | {item['stock']:^6}")