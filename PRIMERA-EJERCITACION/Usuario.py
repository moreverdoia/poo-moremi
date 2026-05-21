class Usuario:
    def __init__(self, nombre, edad, preferencias, contraseña, tipo_usuario="comun"):
        self.nombre = nombre
        self.edad = edad
        self.preferencias = preferencias
        self.contraseña = contraseña
        self.tipo_usuario = tipo_usuario        
        self.libros_prestados = []

    #def tomar_prestado (recibe un objeto de Libro) llama a prestar() y sumarlo de la lista del usuario
    def tomar_prestado(self, libro):
        libro.prestar()
        self.libros_prestados.append(libro)

    #def devolver_libro (recibe un objeto de Libro) llama a devolver() y eliminarlo de la lista del usuario
    def devolver_libro(self, libro):
        libro.devolver()
        self.libros_prestados.remove(libro)

    #def perfil() si el usuario quiere se le entrega la info de su perfil
    def perfil(self):
        print(f'''
              Nombre: {self.nombre}
              Edad:{self.edad}
              Libros prestados: {self.libros_prestados}
              Preferencias: {self.preferencias}''')
    
    #def recomendacion() si el usuario quiere se le entregan recomendaciones
    def recomendacion(self, lista_libros):
        print("Libros recomendados:")

        for libro in lista_libros:

            # Verifica que el libro esté disponible
            if libro.disponibilidad == True:
                if libro.categoria in self.preferencias: # Verifica si la categoría coincide
                    if self.edad < 13 and libro.categoria == "Adulto": # Restricción simple por edad
                        continue
                    print(f"- {libro.titulo} ({libro.categoria})")
        else:
            print("No hay libros que se ajusten a tus preferencias.")
    
    def to_dict(self):
        return {
            "nombre": self.nombre,
            "edad": self.edad,
            "preferencias": self.preferencias,
            "tipo_usuario": self.tipo_usuario,
            "libros_prestados": [l.titulo for l in self.libros_prestados],
            "contraseña": self.contraseña
        }

    @staticmethod
    def from_dict(data):

        usuario = Usuario(
            data["nombre"],
            data["edad"],
            data["preferencias"],
            data["contraseña"],
            data["tipo_usuario"]
        )

        return usuario