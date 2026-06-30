# Clase que representa un libro del sistema

class Libro:

    def __init__(self, id_libro, titulo, autor):
        self.__id = id_libro
        self.__titulo = titulo
        self.__autor = autor
        self.__disponible = True

    # Métodos get
    def get_id(self):
        return self.__id

    def get_titulo(self):
        return self.__titulo

    def get_autor(self):
        return self.__autor

    def get_disponible(self):
        return self.__disponible

    # Métodos set
    def set_disponible(self, estado):
        self.__disponible = estado

    # Mostrar la información del libro
    def mostrar_libro(self):
        print("\n---------------------------")
        print("ID:", self.__id)
        print("Título:", self.__titulo)
        print("Autor:", self.__autor)
        print("Disponible:", self.__disponible)
        print("---------------------------")