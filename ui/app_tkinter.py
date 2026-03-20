import tkinter as tk
from tkinter import ttk, messagebox

class AppTkinter:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Sistema de Registro de Visitantes")
        self.root.geometry("700x450")

        # Variables
        self.cedula_var = tk.StringVar()
        self.nombre_var = tk.StringVar()
        self.motivo_var = tk.StringVar()

        self.crear_interfaz()

    def crear_interfaz(self):
        # ===== FORMULARIO =====
        frame_form = tk.LabelFrame(self.root, text="Datos del Visitante", padx=10, pady=10)
        frame_form.pack(fill="x", padx=10, pady=5)

        tk.Label(frame_form, text="Cédula:").grid(row=0, column=0, sticky="w")
        tk.Entry(frame_form, textvariable=self.cedula_var).grid(row=0, column=1, padx=5)

        tk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="w")
        tk.Entry(frame_form, textvariable=self.nombre_var).grid(row=1, column=1, padx=5)

        tk.Label(frame_form, text="Motivo:").grid(row=2, column=0, sticky="w")
        tk.Entry(frame_form, textvariable=self.motivo_var).grid(row=2, column=1, padx=5)

        # ===== BOTONES =====
        frame_btn = tk.Frame(self.root)
        frame_btn.pack(pady=10)

        tk.Button(frame_btn, text="Registrar", width=15, command=self.registrar).grid(row=0, column=0, padx=5)
        tk.Button(frame_btn, text="Eliminar", width=15, command=self.eliminar).grid(row=0, column=1, padx=5)
        tk.Button(frame_btn, text="Limpiar", width=15, command=self.limpiar_campos).grid(row=0, column=2, padx=5)

        # ===== TABLA =====
        frame_tabla = tk.Frame(self.root)
        frame_tabla.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree = ttk.Treeview(frame_tabla, columns=("Cedula", "Nombre", "Motivo"), show="headings")

        self.tree.heading("Cedula", text="Cédula")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Motivo", text="Motivo")

        self.tree.column("Cedula", width=100)
        self.tree.column("Nombre", width=200)
        self.tree.column("Motivo", width=200)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    # ===== VALIDACIÓN =====
    def validar_campos(self, cedula, nombre, motivo):
        if not cedula or not nombre or not motivo:
            messagebox.showwarning("Error", "Todos los campos son obligatorios")
            return False

        if not cedula.isdigit():
            messagebox.showerror("Error", "La cédula debe contener solo números")
            return False

        if len(cedula) < 8:
            messagebox.showerror("Error", "Cédula inválida")
            return False

        return True

    # ===== FUNCIONES =====
    def registrar(self):
        cedula = self.cedula_var.get()
        nombre = self.nombre_var.get()
        motivo = self.motivo_var.get()

        if not self.validar_campos(cedula, nombre, motivo):
            return

        exito = self.servicio.registrar_visitante(cedula, nombre, motivo)

        if not exito:
            messagebox.showerror("Error", "La cédula ya está registrada")
            return

        messagebox.showinfo("Éxito", "Visitante registrado correctamente")
        self.actualizar_tabla()
        self.limpiar_campos()

    def actualizar_tabla(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        for v in self.servicio.obtener_visitantes():
            self.tree.insert("", "end", values=(v.cedula, v.nombre, v.motivo))

    def eliminar(self):
        seleccionado = self.tree.selection()

        if not seleccionado:
            messagebox.showwarning("Error", "Seleccione un registro")
            return

        confirmar = messagebox.askyesno("Confirmar", "¿Está seguro de eliminar este visitante?")
        if not confirmar:
            return

        item = self.tree.item(seleccionado)
        cedula = item["values"][0]

        self.servicio.eliminar_visitante(cedula)

        messagebox.showinfo("Éxito", "Visitante eliminado")
        self.actualizar_tabla()

    def limpiar_campos(self):
        self.cedula_var.set("")
        self.nombre_var.set("")
        self.motivo_var.set("")