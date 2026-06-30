from libro import Libro

# Lista donde se almacenan los libros
libros = []

while True:

    print("\n===== SISTEMA DE GESTIÓN DE LIBROS =====")
    print("1. Agregar libro")
    print("2. Mostrar libros")
    print("3. Buscar libro")
    print("4. Eliminar libro")
    print("5. Salir")

    try:

        opcion = int(input("Seleccione una opción: "))

        # Agregar libro
        if opcion == 1:

            id_libro = len(libros) + 1

            titulo = input("Título: ")
            autor = input("Autor: ")

            libro = Libro(id_libro, titulo, autor)

            libros.append(libro)

            print("Libro agregado correctamente.")

        # Mostrar libros
        elif opcion == 2:

            if len(libros) == 0:
                print("No existen libros registrados.")

            else:
                print("\n===== LIBROS REGISTRADOS =====")

                for libro in libros:
                    libro.mostrar_libro()

        # Buscar libro
        elif opcion == 3:

            buscar = input("Ingrese el título del libro: ")

            encontrado = False

            for libro in libros:

                if libro.get_titulo().lower() == buscar.lower():
                    libro.mostrar_libro()
                    encontrado = True

            if not encontrado:
                print("Libro no encontrado.")

        # Eliminar libro
        elif opcion == 4:

            eliminar = input("Ingrese el título del libro a eliminar: ")

            eliminado = False

            for libro in libros:

                if libro.get_titulo().lower() == eliminar.lower():
                    libros.remove(libro)
                    eliminado = True
                    print("Libro eliminado correctamente.")
                    break

            if not eliminado:
                print("No existe ese libro.")

        # Salir
        elif opcion == 5:

            print("Gracias por utilizar el sistema.")
            break

        else:
            print("Opción inválida.")

    except ValueError:
        print("Debe ingresar un número válido.")
        