from flask import Flask, jsonify, request

app = Flask(__name__)

# Base de datos temporal
libros = [
    {
        "id": 1,
        "titulo": "Python Básico",
        "autor": "Juan Pérez"
    }
]

# 1. Inicio
@app.route("/")
def inicio():
    return jsonify({
        "mensaje": "Bienvenido al Sistema de Gestión de Libros Electrónicos"
    })

# 2. Mostrar todos los libros
@app.route("/libros", methods=["GET"])
def obtener_libros():
    return jsonify(libros)

# 3. Buscar libro por ID
@app.route("/libros/<int:id>", methods=["GET"])
def obtener_libro(id):

    for libro in libros:
        if libro["id"] == id:
            return jsonify(libro)

    return jsonify({"mensaje": "Libro no encontrado"}), 404

# 4. Agregar libro
@app.route("/libros", methods=["POST"])
def agregar_libro():

    datos = request.get_json()

    nuevo = {
        "id": len(libros) + 1,
        "titulo": datos["titulo"],
        "autor": datos["autor"]
    }

    libros.append(nuevo)

    return jsonify(nuevo), 201

# 5. Actualizar libro
@app.route("/libros/<int:id>", methods=["PUT"])
def actualizar_libro(id):

    datos = request.get_json()

    for libro in libros:

        if libro["id"] == id:

            libro["titulo"] = datos["titulo"]
            libro["autor"] = datos["autor"]

            return jsonify(libro)

    return jsonify({"mensaje": "Libro no encontrado"}), 404

# 6. Eliminar libro
@app.route("/libros/<int:id>", methods=["DELETE"])
def eliminar_libro(id):

    for libro in libros:

        if libro["id"] == id:

            libros.remove(libro)

            return jsonify({"mensaje": "Libro eliminado"})

    return jsonify({"mensaje": "Libro no encontrado"}), 404

# 7. Usuarios
@app.route("/usuarios")
def usuarios():

    return jsonify([
        {
            "id": 1,
            "nombre": "Esteban Salazar"
        }
    ])

# 8. Préstamos
@app.route("/prestamos")
def prestamos():

    return jsonify([
        {
            "id": 1,
            "usuario": "Esteban Salazar",
            "libro": "Python Básico"
        }
    ])

if __name__ == "__main__":
    app.run(debug=True)