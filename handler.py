import json

FILE = 'data.json'

def cargar_datos():
    try:
        with open(FILE, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    
def guardar_datos(data):
    with open(FILE, 'w') as file:
        json.dump(data, file, indent = 4)