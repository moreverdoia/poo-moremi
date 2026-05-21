class Biblioteca:

    def __init__(self, libros):
        self.libros = libros

    # Mostrar disponibles
    def mostrar_disponibles(self):

        print("\n=== LIBROS DISPONIBLES ===")

        for libro in self.libros:

            if libro.disponibilidad:
                print(f"- {libro.titulo}")

    # Buscar libro
    def buscar_libro(self, titulo):

        for libro in self.libros:

            if libro.titulo.lower() == titulo.lower():
                return libro

        return None

    # Agregar libro
    def agregar_libro(self, libro):

        self.libros.append(libro)

        print(f"{libro.titulo} fue agregado a la biblioteca")

    # Eliminar libro
    def eliminar_libro(self, titulo):

        libro = self.buscar_libro(titulo)

        if libro:

            self.libros.remove(libro)

            print(f"{libro.titulo} fue eliminado")

        else:
            print("Libro no encontrado")

    # Mostrar información
    def mostrar_info(self, titulo):

        libro = self.buscar_libro(titulo)

        if libro:
            libro.mas_info()

        else:
            print("Libro no encontrado")