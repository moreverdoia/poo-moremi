from Usuario import *

class Bibliotecario(Usuario):

    def __init__(self, nombre, edad, preferencias):

        super().__init__(
            nombre,
            edad,
            preferencias,
            "admin"
        )