from objetos import *

class SistemaUsuarios:

    def __init__(self, usuarios):
        self.usuarios = usuarios

    # Agregar usuario
    def agregar_usuario(self, usuario):
        self.usuarios.append(usuario)
        print(f"Usuario {usuario.nombre} agregado")

    # Buscar usuario por nombre
    def buscar_usuario(self, nombre_usuario):

        for usuario in self.usuarios:

            if usuario.nombre.lower() == nombre_usuario.lower():
                return usuario

        return None

    # Eliminar usuario
    def eliminar_usuario(self, nombre_usuario):

        usuario = self.buscar_usuario(nombre_usuario)

        if usuario:
            self.usuarios.remove(usuario)
            print(f"Usuario {nombre_usuario} eliminado")

        else:
            print("Usuario no encontrado")

    # Mostrar todos los usuarios
    def mostrar_usuarios(self):

        print("\n=== USUARIOS ===")

        for usuario in self.usuarios:
            print(f"- {usuario.nombre} ({usuario.tipo_usuario})")

    # Ver préstamos de todos
    def ver_prestamos(self):

        print("\n=== PRÉSTAMOS ACTIVOS ===")

        for usuario in self.usuarios:

            if len(usuario.libros_prestados) > 0:

                print(f"\n{usuario.nombre}:")

                for libro in usuario.libros_prestados:
                    print(f"- {libro.titulo}")

    # Login
    def login(self):

        while True:

            print("\n--- LOGIN ---")

            nombre = input("Nombre de usuario: ")

            usuario = self.buscar_usuario(nombre)

            if usuario:
                print(f"\nBienvenido {usuario.nombre}")
                return usuario

            else:
                print("Usuario inexistente")