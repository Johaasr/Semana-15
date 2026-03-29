import tkinter as tk
from tkinter import ttk
from servicios.tarea_servicio import TareaServicio

class AppTkinter:

    def __init__(self, root):

        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        self.entry.bind("<Return>", self.agregar_tarea)

        tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea).pack(pady=5)
        tk.Button(root, text="Marcar Completada", command=self.marcar_completada).pack(pady=5)
        tk.Button(root, text="Eliminar", command=self.eliminar_tarea).pack(pady=5)

        self.tree = ttk.Treeview(root, columns=("ID", "Descripción"), show="headings")

        self.tree.heading("ID", text="ID")
        self.tree.heading("Descripción", text="Descripción")

        self.tree.pack(pady=10)

        self.tree.bind("<Double-1>", self.doble_click)

    # -------- FUNCIONES -------- #

    def agregar_tarea(self, event=None):
        descripcion = self.entry.get().strip()

        if descripcion == "":
            return

        self.servicio.agregar_tarea(descripcion)
        self.entry.delete(0, tk.END)

        self.actualizar_tabla()

    def marcar_completada(self):
        seleccion = self.tree.selection()

        if not seleccion:
            return

        item = self.tree.item(seleccion)
        id = item["values"][0]

        self.servicio.completar_tarea(id)
        self.actualizar_tabla()

    def eliminar_tarea(self):
        seleccion = self.tree.selection()

        if not seleccion:
            return

        item = self.tree.item(seleccion)
        id = item["values"][0]

        self.servicio.eliminar_tarea(id)
        self.actualizar_tabla()

    def doble_click(self, event):
        self.marcar_completada()

    def actualizar_tabla(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for tarea in self.servicio.obtener_todos():
            descripcion = tarea.descripcion

            if tarea.completada:
                descripcion = "[V] " + descripcion

            self.tree.insert("", "end", values=(tarea.id, descripcion))