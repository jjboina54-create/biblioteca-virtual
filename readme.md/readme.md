# Biblioteca Virtual en 

## Descripción

Este proyecto es una aplicación de escritorio desarrollada en Python que permite gestionar una biblioteca virtual de forma sencilla.
El sistema facilita el registro, préstamo y devolución de libros, además de mostrar su disponibilidad.

---

## Objetivo

Desarrollar una aplicación básica que permita organizar libros de manera digital, reemplazando el control manual y mejorando la gestión.

---

## Funcionalidades

* Registrar libros (título y autor)
* Mostrar lista de libros
* Prestar libros
* Devolver libros
* Visualizar disponibilidad (Disponible / Prestado)

---

## Tecnologías utilizadas

* **Python**
* **SQLite** (base de datos local)
* **Tkinter** (interfaz gráfica)

---

## Estructura del proyecto

```
biblioteca-virtual/
│
├── main.py              # Punto de inicio del programa
├── database.py          # Configuración y conexión a la base de datos
├── funciones.py         # Lógica del sistema (CRUD de libros)
├── interfaz.py          # Interfaz gráfica con Tkinter
├── biblioteca.db        # Base de datos (se genera automáticamente)
└── README.md            # Documentación del proyecto
```

---

## Instalación y ejecución

### 1. Requisitos

* Tener Python instalado (versión 3.x)

### 2. Ejecutar el programa

Abrir la terminal en la carpeta del proyecto y ejecutar:

```
python main.py
```

---

## Uso del sistema

1. Ingresar el título y autor del libro
2. Hacer clic en **Registrar Libro**
3. Seleccionar un libro de la lista
4. Usar las opciones:

   * **Mostrar Libros** → actualiza la lista
   * **Prestar Libro** → cambia el estado a prestado
   * **Devolver Libro** → cambia el estado a disponible

---

## Funcionamiento interno

* La base de datos SQLite almacena los libros
* Cada libro tiene:

  * ID
  * Título
  * Autor
  * Estado (Disponible o Prestado)
* La aplicación se divide en módulos para mejorar la organización:

  * **database.py** → conexión a la base de datos
  * **funciones.py** → operaciones CRUD
  * **interfaz.py** → interacción con el usuario

---

## Posibles mejoras

* Sistema de usuarios
* Registro de fechas de préstamo
* Buscador de libros
* Interfaz gráfica más avanzada
* Validación de datos

---

## Notas

* La base de datos se crea automáticamente al ejecutar el programa
* No requiere instalación de librerías externas
* Proyecto con fines educativos




