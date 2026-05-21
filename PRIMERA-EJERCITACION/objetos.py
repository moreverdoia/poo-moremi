from Libro import *
from Usuario import *
from Bibliotecario import *
from Biblioteca import *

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

usuario1 = Usuario("Morena", 17, ["Fantasía"], "123")
usuario2 = Usuario("Emilia", 17, ["Distopía"], "456")
usuario3 = Bibliotecario("Carlos", 35, ["Historia"], "789", "admin")

biblioteca = [libro1, libro2, libro3, libro4, libro5, libro6, libro7, libro8, libro9, libro10]

usuarios = [usuario1, usuario2, usuario3]