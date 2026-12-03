from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

# Conectar con la base de datos 
def conectar():
    return sqlite3.connect("mascotas.db")

# Crear la base de datos y redistrar mascotas

def crear_base_datos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS mascotas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            especie TEXT,
            edad INTEGER
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM mascotas")
    cantidad = cursor.fetchone()[0]

    if cantidad == 0:
        mascotas = [
            ("Sandy", "Perro", 4),
            ("Mandy", "Gato", 3),
            ("Buzz", "Tortuga", 8),
            ("Sam", "Perro", 7),
            ("Sprout", "Gato", 4),
            ("Spike", "Gato", 6),
            ("Shelly", "Perro", 7),
            ("Gigi", "Conejo", 2),
            ("Otis", "Pez", 1),
            ("Luna", "Gato", 3)
        ]

        cursor.executemany("""
            INSERT INTO mascotas (nombre, especie, edad)
            VALUES (?,?,?)
        """, mascotas)

    conexion.commit()
    conexion.close()

# Pagina principal y busquedas
@app.route("/", methods=["GET"])
def inicio():

    conexion = conectar()
    cursor = conexion.cursor()

    busqueda = request.args.get("busqueda", "todas0")
    mascotas = []

    if busqueda == "perros":
        cursor.execute(
            "SELECT * FROM mascotas WHERE especie = ?",
            ("Perro",)
        )

    elif busqueda == "letra":
        cursor.execute(
            "SELECT * FROM mascotas WHERE nombre LIKE ?",
            ("S%",)
        )

    elif busqueda == "edad":
        cursor.execute(
            "SELECT * FROM mascotas WHERE edad > ?",
            (5,)
        )

    else:
        cursor.execute("SELECT * FROM mascotas")

    mascotas = cursor.fetchall()

    conexion.close()

    return render_template(
        "index.html",
        mascotas=mascotas,
        busqueda=busqueda
    )

crear_base_datos()

if __name__ == "__main__":
    app.run(debug=True)
