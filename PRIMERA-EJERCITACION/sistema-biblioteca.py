class Libro:
    def __init__(self, titulo, autor, disponibilidad, categoria, síntesis):
        self.titulo = titulo
        self.autor = autor
        self.disponibilidad = disponibilidad
        self.categoria = categoria
        self.síntesis = síntesis

    #def prestar() cambia estado a NO DISPONIBLE (assert)
    def prestar(self):
        if self.disponibilidad == False: 
            print("El libro no está disponible :(")
        else:
            print(f'El libro "{self.titulo}" fue prestado')
            self.disponibilidad = False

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
    def __init__(self, nombre, edad, libros_prestados, preferencias, tipo_usuario="comun"):
        self.nombre = nombre
        self.edad = edad
        self.libros_prestados = []
        self.preferencias = preferencias
        self.tipo_usuario = tipo_usuario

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

class Bibliotecario(Usuario):
    def __init__(self, nombre, edad, libros_prestados, preferencias, tipo_usuario):
        self.tipo_usuario = "admin"
        super().__init__(nombre, edad, libros_prestados, preferencias, "admin")

    def agregar_libro(self, biblioteca, libro):
        biblioteca.append(libro)
        print(f"{libro.titulo} fue agregado a la biblioteca")


    # Eliminar un libro de la biblioteca
    def eliminar_libro(self, biblioteca, libro):
        if libro in biblioteca:
            biblioteca.remove(libro)
            print(f"{libro.titulo} fue eliminado")
        else:
            print("El libro no existe")


    # Cambiar disponibilidad
    def cambiar_disponibilidad(self, libro, estado):
        libro.disponibilidad = estado
        print(f"Disponibilidad de {libro.titulo} cambiada")


    # Modificar categoría
    def modificar_categoria(self, libro, nueva_categoria):
        libro.categoria = nueva_categoria
        print(f"Categoría actualizada a {nueva_categoria}")


    # Ver todos los préstamos
    def ver_prestamos(self, usuarios):

        print("=== PRÉSTAMOS ACTIVOS ===")

        for usuario in usuarios:

            if len(usuario.libros_prestados) > 0:

                print(f"\n{usuario.nombre}:")

                for libro in usuario.libros_prestados:
                    print(f"- {libro.titulo}")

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

usuario1 = Usuario("Morena", 17, 1, ["Fantasía"], "comun")
usuario2 = Usuario("Emilia", 17, 2, ["Distopía"], "comun")
usuario3 = Bibliotecario("Carlos", 35, 0, ["Historia"], "admin")

biblioteca = [libro1, libro2, libro3, libro4, libro5, libro6, libro7, libro8, libro9, libro10]

usuarios = [usuario1, usuario2, usuario3]

def buscar_usuario(nombre_usuario):
    for usuario in usuarios:
        if usuario.nombre == nombre_usuario:
            return usuario
        
    return None

while True:
    print("\n--- LOGIN ---")

    usuario_ingresado=input("Nombre de usuario: ")

    usuario_actual=buscar_usuario(usuario_ingresado)

    if usuario_actual:
        print(f"\nBienvenido {usuario_actual.nombre}")
        break

    else:

        print("Usuario inexistente")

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


    if usuario_actual.tipo_usuario=="admin":
        print("8. Agregar libro")
        print("9. Eliminar libro")
        print("10. Ver libros prestados")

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
        usuario_actual.perfil()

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

    elif opcion == "8" and usuario_actual.tipo_usuario == "admin":
        titulo = input("Título del libro: ")
        autor = input("Autor: ")
        categoria = input("Categoría: ")
        síntesis = input("Síntesis: ")

        nuevo_libro = Libro(titulo, autor, categoria, True, síntesis)

        usuario_actual.agregar_libro(biblioteca, nuevo_libro)


    elif opcion == "9" and usuario_actual.tipo_usuario == "admin":
        titulo = input("Libro a eliminar: ")

        for libro in biblioteca:
            if libro.titulo == titulo:
                usuario_actual.eliminar_libro(biblioteca, libro)
                break


    elif opcion == "10" and usuario_actual.tipo_usuario == "admin":

        usuario_actual.ver_prestamos(usuarios)


    else:
        print("Opción inválida.")

#FALTARÍA HACER QUE AL SALIR VUELVA A APARECER EL LOGIN Y SE GUARDEN LOS DATOS ANTERIORES