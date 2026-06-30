# Clase que representa a un usuario del sistema

class Usuario:

    # Constructor de la clase
    def __init__(self, id_usuario, nombre, correo):
        self.__id = id_usuario
        self.__nombre = nombre
        self.__correo = correo

    # Métodos get
    def get_id(self):
        return self.__id

    def get_nombre(self):
        return self.__nombre

    def get_correo(self):
        return self.__correo

    # Métodos set
    def set_nombre(self, nombre):
        self.__nombre = nombre

    def set_correo(self, correo):
        self.__correo = correo

    # Mostrar la información del usuario
    def mostrar_datos(self):
        print("\n===== DATOS DEL USUARIO =====")
        print("ID:", self.__id)
        print("Nombre:", self.__nombre)
        print("Correo:", self.__correo)
        