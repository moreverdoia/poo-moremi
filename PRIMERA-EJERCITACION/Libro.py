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

    def to_dict(self):
        return {
            "titulo": self.titulo,
            "autor": self.autor,
            "categoria": self.categoria,
            "disponibilidad": self.disponibilidad,
            "sintesis": self.sintesis
        }


    @staticmethod
    def from_dict(data):
        return Libro(
            data["titulo"],
            data["autor"],
            data["categoria"],
            data["disponibilidad"],
            data["sintesis"]
        )