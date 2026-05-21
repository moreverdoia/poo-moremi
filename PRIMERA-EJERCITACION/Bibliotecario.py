from Usuario import *

class Bibliotecario(Usuario):

    def __init__(self, nombre, edad, preferencias, contraseña, tipo_usuario):

        super().__init__(
            nombre,
            edad,
            preferencias,
            contraseña,
            "admin"
        )
    
    def verificar_password(self):

        contraseña = input("Ingrese contraseña: ")

        return self.contraseña == contraseña