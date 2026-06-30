# Clase que representa un préstamo de un libro

class Prestamo:

    # Constructor de la clase
    def __init__(self, id_prestamo, usuario, libro):
        self.__id = id_prestamo
        self.__usuario = usuario
        self.__libro = libro
        self.__estado = "Activo"

    # Métodos get
    def get_id(self):
        return self.__id

    def get_usuario(self):
        return self.__usuario

    def get_libro(self):
        return self.__libro

    def get_estado(self):
        return self.__estado

    # Método para finalizar el préstamo
    def devolver_libro(self):
        self.__estado = "Devuelto"

    # Mostrar la información del préstamo
    def mostrar_prestamo(self):
        print("\n===== PRÉSTAMO =====")
        print("ID:", self.__id)
        print("Usuario:", self.__usuario)
        print("Libro:", self.__libro)
        print("Estado:", self.__estado)
        
        