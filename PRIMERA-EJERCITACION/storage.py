import json
from Libro import *

def guardar_libros(libros, archivo="libros.json"):

    data = [libro.to_dict() for libro in libros]

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


def cargar_libros(archivo="libros.json"):

    try:
        with open(archivo, "r", encoding="utf-8") as f:
            data = json.load(f)

        return [Libro.from_dict(l) for l in data]

    except FileNotFoundError:
        return []
    
def cargar_usuarios(usuarios, archivo="usuarios.json"):

    data = [u.to_dict() for u in usuarios]

    with open(archivo, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)