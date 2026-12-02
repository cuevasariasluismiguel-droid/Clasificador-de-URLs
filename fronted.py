import tkinter

from tkinter import messagebox

from clasificadorurlsfinal import ClasificadorURLs

import sqlite3

conexion = sqlite3.connect("clasificadorurls.db")
cursor = conexion.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS historial (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    url TEXT NOT NULL,
    https TEXT NOT NULL,
    dominio TEXT NOT NULL
)
""")

conexion.commit()
 
 
ventana = tkinter.Tk()
ventana.title("Clasificador URLs")
ventana.geometry("650x400")
 
def mostrar_pagina(nombre):

    for widget in contenido.winfo_children():
        widget.destroy()
    
    print("Página seleccionada:", nombre)

    if nombre == "Inicio":
        titulo = tkinter.Label(
            contenido,
            text="Bienvenido a ClasificadorURLs",
            font=("Arial", 18),
            bg="white"
        )
        titulo.pack(pady=50)

    elif nombre == "Clasificar URLs":

        titulo = tkinter.Label(
            contenido,
            text="Clasificar una dirección web",
            font=("Arial", 18),
            bg="white"
        )
        titulo.pack(pady=30)

        etiqueta = tkinter.Label(
            contenido,
            text="Introduce una URL:",
            bg="white"
        )
        etiqueta.pack()

        entrada_url = tkinter.Entry(contenido, width=40)
        entrada_url.pack(pady=10)

        resultado = tkinter.Label(
            contenido,
            text="",
            bg="blue",
            fg="white"
        )
        resultado.pack(pady=10)

        def obtener_url():
            link = entrada_url.get()

            clasificador = ClasificadorURLs(link)

            usa_https = clasificador.verificar_https()
            tipo_dominio = clasificador.verificar_dominio()

            cursor.execute(
            "INSERT OR IGNORE INTO historial (url, https, dominio) VALUES (?, ?, ?)",
            (link, str(usa_https), tipo_dominio)
        )

            conexion.commit()

            resultado.config(
                text=f"URL: {link}\n"
                     f"HTTPS: {usa_https}\n"
                     f"Dominio: {tipo_dominio}"
            )

        boton = tkinter.Button(
            contenido,
            text="Clasificar",
            command=obtener_url
        )
        boton.pack(pady=10)

    elif nombre == "Historial":
        titulo = tkinter.Label(
            contenido,
            text="Historial de URLs",
            font=("Arial", 18),
            bg="white"
        )
        titulo.pack(pady=50)

        cursor.execute("SELECT * FROM historial")
        registros = cursor.fetchall()

        lista = tkinter.Listbox(
            contenido,
            width=75,
            height=10
        )
        lista.pack(pady=10)

        for registro in registros:
            lista.insert(
                tkinter.END,
                f"ID: {registro[0]} | URL: {registro[1]}"


            )

        def eliminar_url():
            seleccion = lista.curselection()

            if seleccion:
                indice = seleccion[0]
                elemento = lista.get(indice)

                id_url = int(elemento.split("|")[0].replace("ID:", "").strip())

                confirmar = messagebox.askyesno(
                    "Confirmar eliminación",
                    "¿Estás seguro de que deseas eliminar esta URL?"
                )

                if confirmar:
                    cursor.execute(
                        "DELETE FROM historial WHERE id = ?",
                        (id_url,)
                    )

                    conexion.commit()

                    lista.delete(indice)


        boton_eliminar = tkinter.Button(
            contenido,
            text="Eliminar URL seleccionada",
            command=eliminar_url
        )
        boton_eliminar.pack(pady=10)

sidebar = tkinter.Frame(ventana, bg="#2c3e50", width=180)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)
 
tkinter.Label(
    sidebar,
    text="CLASIFICADOR URLs",
    bg="#2c3e50",
    fg="white"
).pack(pady=20)
 
tkinter.Button(
    sidebar,
    text="Inicio",
    command=lambda: mostrar_pagina("Inicio")
).pack(fill="x", padx=10, pady=5)
 
tkinter.Button(
    sidebar,
    text="Clasificar URL",
    command=lambda: mostrar_pagina("Clasificar URLs")
).pack(fill="x", padx=10, pady=5)
 
tkinter.Button(
    sidebar,
    text="Historial",
    command=lambda: mostrar_pagina("Historial")
).pack(fill="x", padx=10, pady=5)
 
contenido = tkinter.Frame(ventana, bg="blue")
contenido.pack(side="right", fill="both", expand=True)
 
titulo = tkinter.Label(
    contenido,
    text="Bienvenido al Clasificador de URLs",
    font=("Arial", 18),
    bg="white"
)
titulo.pack(pady=50)
 
ventana.mainloop()