class Libro:
    def __init__(self, titulo, autor, disponibilidad, categoria, síntesis):
        self.titulo = titulo
        self.autor = autor
        self.disponibilidad = disponibilidad
        self.categoria = categoria
        self.síntesis = síntesis

    #def prestar() cambia estado a NO DISPONIBLE (assert)
    def prestar(self):
        assert self.disponibilidad == True, "El libro no está disponible :("
        self.disponibilidad = False
        print(f'El libro "{self.titulo}" fue prestado')

    #def devolver() cambia estado a DISPONIBLE
    def devolver(self):
        self.disponibilidad = True
        print(f'El libro "{self.titulo}" fue devuelto')

    #def mas_info() si el usuario quiere se le entrega la info del libro
    def mas_info(self):
        print(f'''Título: {self.titulo}
               Autor:{self.autor}
               Disponibilidad: {self.disponibilidad}
               Categoria: {self.categoria}
               Síntesis: {self.síntesis}''')


class Usuario:
    def __init__(self, nombre, edad, libros_prestados, preferencias):
        self.nombre = nombre
        self.edad = edad
        self.libros_prestados = []
        self.preferencias = preferencias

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
        print(f'''Nombre: {self.nombre}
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

libro1 = Libro("Harry Potter", "Rowling", True, "Fantasía", "Magia")
libro2 = Libro("IT", "Stephen King", True, "Terror", "Payaso")
libro3 = Libro("Dune", "Frank Herbert", True, "Ciencia ficción", "Planetas")
libro4 = Libro("El Hobbit", "J.R.R. Tolkien", True, "Fantasía", "La aventura de Bilbo Bolsón y un grupo de enanos.")
libro5 = Libro("Los Juegos del Hambre", "Suzanne Collins", True, "Distopía", "Un torneo mortal organizado por un gobierno autoritario.")
libro6 = Libro("Drácula", "Bram Stoker", True, "Terror", "La historia del famoso vampiro Conde Drácula.")
libro7 = Libro("Orgullo y Prejuicio", "Jane Austen", True, "Romance", "Una historia sobre amor, diferencias sociales y prejuicios.")
libro8 = Libro("Fundación", "Isaac Asimov", True, "Ciencia ficción", "Un científico intenta salvar el conocimiento de la galaxia.")
libro9 = Libro("Percy Jackson y el ladrón del rayo", "Rick Riordan", True, "Fantasía", "Un joven descubre que es hijo de un dios griego.")
libro10 = Libro("Sherlock Holmes: Estudio en escarlata", "Arthur Conan Doyle", True, "Misterio", "El primer caso del detective Sherlock Holmes.")

usuario1 = Usuario("Morena", 17, 1, ["Fantasía"])
usuario2 = Usuario("Emilia", 17, 2, ["Distopía"])

biblioteca = [libro1, libro2, libro3, libro4, libro5, libro6, libro7, libro8, libro9, libro10]

#usuario1.recomendacion(biblioteca)

while True:
    print("\n===== BIBLIOTECA =====")
    print("1. Ver libros disponibles")
    print("2. Pedir libro prestado")
    print("3. Devolver libro")
    print("4. Ver mi perfil")
    print("5. Ver información de un libro")
    print("6. Ver recomendaciones")
    print("7. Salir")

    opcion = input("Elegí una opción: ")

    # VER LIBROS
    if opcion == "1":
        print("\nLibros disponibles:")
        for libro in biblioteca:
            if libro.disponibilidad == True:
                print(f"- {libro.titulo}")

    # PRESTAR LIBRO
    elif opcion == "2":
        titulo = input("Ingrese el título del libro: ")
        encontrado = False

        for libro in biblioteca:
            if libro.titulo.lower() == titulo.lower():
                usuario1.tomar_prestado(libro)
                encontrado = True
                break

        if encontrado == False:
            print("Libro no encontrado.")

    # DEVOLVER LIBRO
    elif opcion == "3":
        titulo = input("Ingrese el título del libro a devolver: ")
        encontrado = False

        for libro in usuario1.libros_prestados:

            if libro.titulo.lower() == titulo.lower():
                usuario1.devolver_libro(libro)
                encontrado = True
                break

        if encontrado == False:
            print("Ese libro no está en tus préstamos.")

    # PERFIL
    elif opcion == "4":
        usuario1.mas_info()

    # INFO LIBRO
    elif opcion == "5":
        titulo = input("Ingrese el título del libro: ")
        encontrado = False

        for libro in biblioteca:
            if libro.titulo.lower() == titulo.lower():
                libro.mas_info()
                encontrado = True
                break

        if encontrado == False:
            print("Libro no encontrado.")

    # RECOMENDACIONES
    elif opcion == "6":
        usuario1.recomendacion(biblioteca)

    # SALIR
    elif opcion == "7":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida.")