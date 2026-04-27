import sqlite3

def conectar():
    return sqlite3.connect("biblioteca.db")

def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS libros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT,
        autor TEXT,
        disponible INTEGER
    )
    """)

    conexion.commit()
    conexion.close()