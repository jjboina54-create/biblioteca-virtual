from tkinter import *
from funciones import registrar_libro, obtener_libros, prestar_libro, devolver_libro

def iniciar_interfaz():

    def agregar():
        titulo = entry_titulo.get()
        autor = entry_autor.get()

        if titulo and autor:
            registrar_libro(titulo, autor)
            mostrar()
            entry_titulo.delete(0, END)
            entry_autor.delete(0, END)

    def mostrar():
        lista.delete(0, END)
        for libro in obtener_libros():
            estado = "Disponible" if libro[3] == 1 else "Prestado"
            lista.insert(END, f"{libro[0]} - {libro[1]} ({libro[2]}) [{estado}]")

    def prestar():
        seleccionado = lista.get(ACTIVE)
        if seleccionado:
            id_libro = seleccionado.split(" - ")[0]
            prestar_libro(id_libro)
            mostrar()

    def devolver():
        seleccionado = lista.get(ACTIVE)
        if seleccionado:
            id_libro = seleccionado.split(" - ")[0]
            devolver_libro(id_libro)
            mostrar()

    ventana = Tk()
    ventana.title("Biblioteca Virtual")
    ventana.geometry("400x400")

    Label(ventana, text="Título").pack()
    entry_titulo = Entry(ventana)
    entry_titulo.pack()

    Label(ventana, text="Autor").pack()
    entry_autor = Entry(ventana)
    entry_autor.pack()

    Button(ventana, text="Registrar Libro", command=agregar).pack()

    lista = Listbox(ventana, width=50)
    lista.pack()

    Button(ventana, text="Mostrar Libros", command=mostrar).pack()
    Button(ventana, text="Prestar Libro", command=prestar).pack()
    Button(ventana, text="Devolver Libro", command=devolver).pack()

    mostrar()
    ventana.mainloop()