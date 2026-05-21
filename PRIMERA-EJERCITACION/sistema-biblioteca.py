from Libro import *
from Usuario import *
from Bibliotecario import *
from objetos import *
from SistemaUsuarios import *
from Biblioteca import *
from storage import *

#VERIFICAR PEDIDO CONTRASEÑA A BIBLIOTECARIO Y MOSTRAR TITULOS EN VER MI PERFIL (NO LA LISTA)

# =========================
# CARGA DE DATOS (JSON)
# =========================

libros_lista = cargar_libros()
usuarios_lista = guardar_usuarios(usuarios)

# =========================
# SISTEMAS
# =========================

sistema_usuarios = SistemaUsuarios(usuarios)
sistema_biblioteca = Biblioteca(biblioteca)

# =========================
# LOOP PRINCIPAL
# =========================

while True:

    # LOGIN
    usuario_actual = sistema_usuarios.login()

    while True:

        print("\n===== BIBLIOTECA =====")
        print("1. Ver libros disponibles")
        print("2. Pedir libro prestado")
        print("3. Devolver libro")
        print("4. Ver mi perfil")
        print("5. Ver información de un libro")
        print("6. Ver recomendaciones")

        if usuario_actual.tipo_usuario == "admin":
            print("7. Agregar libro")
            print("8. Eliminar libro")
            print("9. Ver libros prestados")

        print("x. Cerrar sesión")

        opcion = input("Elegí una opción: ")

        # =========================
        # VER LIBROS
        # =========================
        if opcion == "1":

            sistema_biblioteca.mostrar_disponibles()

        # =========================
        # PEDIR LIBRO
        # =========================
        elif opcion == "2":

            titulo = input("Ingrese el título del libro: ")

            libro = sistema_biblioteca.buscar_libro(titulo)

            if libro:

                if libro.disponibilidad:

                    usuario_actual.tomar_prestado(libro)

                    guardar_libros(sistema_biblioteca.libros)
                    guardar_usuarios(sistema_usuarios.usuarios)

                else:
                    print("Ese libro no está disponible")

            else:
                print("Libro no encontrado")

        # =========================
        # DEVOLVER LIBRO
        # =========================
        elif opcion == "3":

            titulo = input("Ingrese el título del libro a devolver: ")

            libro = sistema_biblioteca.buscar_libro(titulo)

            if libro and libro in usuario_actual.libros_prestados:

                usuario_actual.devolver_libro(libro)

                guardar_libros(sistema_biblioteca.libros)
                guardar_usuarios(sistema_usuarios.usuarios)

            else:
                print("Ese libro no está en tus préstamos")

        # =========================
        # PERFIL
        # =========================
        elif opcion == "4":

            usuario_actual.perfil()

        # =========================
        # INFO LIBRO
        # =========================
        elif opcion == "5":

            titulo = input("Ingrese el título del libro: ")

            sistema_biblioteca.mostrar_info(titulo)

        # =========================
        # RECOMENDACIONES
        # =========================
        elif opcion == "6":

            usuario_actual.recomendacion(sistema_biblioteca.libros)

        # =========================
        # LOGOUT
        # =========================
        elif opcion == "x":

            print("Cerrando sesión...")

            guardar_libros(sistema_biblioteca.libros)
            guardar_usuarios(sistema_usuarios.usuarios)

            break

        # =========================
        # AGREGAR LIBRO
        # =========================
        elif opcion == "7" and usuario_actual.tipo_usuario == "admin":

            titulo = input("Título del libro: ")
            autor = input("Autor: ")
            categoria = input("Categoría: ")
            sintesis = input("Síntesis: ")

            nuevo_libro = Libro(
                titulo,
                autor,
                categoria,
                True,
                sintesis
            )

            if usuario_actual.verificar_contraseña():
                sistema_biblioteca.agregar_libro(nuevo_libro)
                guardar_libros(sistema_biblioteca.libros)

            else:
                print("Contraseña incorrecta")



        # =========================
        # ELIMINAR LIBRO
        # =========================
        elif opcion == "8" and usuario_actual.tipo_usuario == "admin":

            titulo = input("Libro a eliminar: ")

            sistema_biblioteca.eliminar_libro(titulo)

            guardar_libros(sistema_biblioteca.libros)

        # =========================
        # PRÉSTAMOS ADMIN
        # =========================
        elif opcion == "9" and usuario_actual.tipo_usuario == "admin":

            sistema_usuarios.ver_prestamos()

        else:
            print("Opción inválida.")