from database import conectar

def registrar_libro(titulo, autor):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute(
        "INSERT INTO libros (titulo, autor, disponible) VALUES (?, ?, 1)",
        (titulo, autor)
    )

    conexion.commit()
    conexion.close()


def obtener_libros():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM libros")
    libros = cursor.fetchall()

    conexion.close()
    return libros


def prestar_libro(id_libro):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("UPDATE libros SET disponible = 0 WHERE id = ?", (id_libro,))
    conexion.commit()
    conexion.close()


def devolver_libro(id_libro):
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("UPDATE libros SET disponible = 1 WHERE id = ?", (id_libro,))
    conexion.commit()
    conexion.close()