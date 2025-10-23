#Estructuras de Datos
#Fase 3_Componente Practico_Practicas Simuladas
#Nombre_Estudiante:Brandon Stiven Molina Baron
#Curso:310305_27
#Tutor:Cristian Ivan Dulcey Gutierrez 

import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from collections import deque

# Estructuras de datos
pila = []
cola = deque()
lista = []

# Clase principal
class EstructuraDatosUsuario:
    def __init__(self, tipo_id, identificacion, nombre, edad, estrato, atencion, fecha):
        self.tipo_id = tipo_id
        self.identificacion = identificacion
        self.nombre = nombre
        self.edad = edad
        self.estrato = estrato
        self.atencion = atencion
        self.fecha = fecha
        self.copago = self.calcular_copago()

    def calcular_copago(self):
        if self.atencion == "Medicina General":
            return {1:0, 2:0, 3:10000, 4:15000, 5:20000, 6:30000}.get(self.estrato, 0)
        else:
            return {1:0, 2:0, 3:0, 4:5000, 5:10000, 6:20000}.get(self.estrato, 0)

# Ventana de login
def mostrar_login():
    login = tk.Tk()
    login.title("Login - Salvando Vidas")
    login.geometry("300x150")

    def verificar():
        if clave.get() == "unad":
            login.destroy()
            mostrar_formulario()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")

    def mostrar_acerca_de():
        messagebox.showinfo("Acerca de", "Curso: Estructura de Datos\nEstudiante: Brandon\nGrupo: 2")

    tk.Label(login, text="Contraseña:").pack(pady=5)
    clave = tk.Entry(login, show="*")
    clave.pack()
    tk.Button(login, text="Ingresar", command=verificar).pack(pady=5)
    tk.Button(login, text="Acerca de", command=mostrar_acerca_de).pack()
    tk.Button(login, text="Salir", command=login.quit).pack(pady=5)
    login.mainloop()

# Ventana principal
def mostrar_formulario():
    app = tk.Tk()
    app.title("EPS Salvando Vidas - Control de Usuarios")
    app.geometry("800x600")

    # Variables
    tipo_id = tk.StringVar()
    identificacion = tk.StringVar()
    nombre = tk.StringVar()
    edad = tk.StringVar()
    estrato = tk.IntVar()
    atencion = tk.StringVar()
    fecha = tk.StringVar()
    estructura = tk.StringVar(value="Pila")

    # Funciones
    def registrar():
        try:
            user = EstructuraDatosUsuario(
                tipo_id.get(),
                int(identificacion.get()),
                nombre.get(),
                int(edad.get()),
                estrato.get(),
                atencion.get(),
                fecha.get()
            )
        except:
            messagebox.showerror("Error", "Datos inválidos")
            return

        if estructura.get() == "Pila":
            pila.append(user)
            actualizar_tree(tree_pila, pila)
        elif estructura.get() == "Cola":
            cola.append(user)
            actualizar_tree(tree_cola, cola)
        else:
            lista.append(user)
            actualizar_tree(tree_lista, lista)

        limpiar()

    def limpiar():
        tipo_id.set("")
        identificacion.set("")
        nombre.set("")
        edad.set("")
        estrato.set(1)
        atencion.set("")
        fecha.set(datetime.now().strftime("%d/%m/%Y"))

    def actualizar_tree(tree, datos):
        tree.delete(*tree.get_children())
        for u in datos:
            tree.insert("", "end", values=(u.tipo_id, u.identificacion, u.nombre, u.edad, u.estrato, u.atencion, u.copago, u.fecha))

    def reporte():
        if estructura.get() == "Pila":
            total = sum(u.copago for u in pila)
            messagebox.showinfo("Reporte", f"Total copagos en pila: ${total}")
        elif estructura.get() == "Cola":
            messagebox.showinfo("Reporte", f"Cantidad de registros en cola: {len(cola)}")
        else:
            if lista:
                promedio = sum(u.edad for u in lista) / len(lista)
                messagebox.showinfo("Reporte", f"Promedio de edad en lista: {promedio:.2f}")
            else:
                messagebox.showinfo("Reporte", "Lista vacía")

    def eliminar():
        if estructura.get() == "Pila" and pila:
            pila.pop()
            actualizar_tree(tree_pila, pila)
        elif estructura.get() == "Cola" and cola:
            cola.popleft()
            actualizar_tree(tree_cola, cola)
        elif estructura.get() == "Lista":
            id_buscado = identificacion.get()
            for u in lista:
                if str(u.identificacion) == id_buscado:
                    lista.remove(u)
                    actualizar_tree(tree_lista, lista)
                    break

    # Formulario
    tk.Label(app, text="Tipo ID").pack()
    ttk.Combobox(app, textvariable=tipo_id, values=["CC", "CE", "NUIP", "PAS"]).pack()

    tk.Label(app, text="Número ID").pack()
    tk.Entry(app, textvariable=identificacion).pack()

    tk.Label(app, text="Nombre").pack()
    tk.Entry(app, textvariable=nombre).pack()

    tk.Label(app, text="Edad").pack()
    tk.Entry(app, textvariable=edad).pack()

    tk.Label(app, text="Estrato").pack()
    ttk.Combobox(app, textvariable=estrato, values=[1,2,3,4,5,6]).pack()

    tk.Label(app, text="Atención").pack()
    ttk.Combobox(app, textvariable=atencion, values=["Medicina General", "Laboratorio"]).pack()

    tk.Label(app, text="Fecha").pack()
    tk.Entry(app, textvariable=fecha).pack()
    fecha.set(datetime.now().strftime("%d/%m/%Y"))

    tk.Label(app, text="Estructura").pack()
    ttk.Combobox(app, textvariable=estructura, values=["Pila", "Cola", "Lista"]).pack()

    tk.Button(app, text="Registrar", command=registrar).pack(pady=5)
    tk.Button(app, text="Limpiar", command=limpiar).pack(pady=5)
    tk.Button(app, text="Reporte", command=reporte).pack(pady=5)
    tk.Button(app, text="Eliminar", command=eliminar).pack(pady=5)
    tk.Button(app, text="Salir", command=app.quit).pack(pady=5)

    # Treeviews
    tree_pila = ttk.Treeview(app, columns=("Tipo ID", "ID", "Nombre", "Edad", "Estrato", "Atención", "Copago", "Fecha"), show="headings")
    for col in tree_pila["columns"]:
        tree_pila.heading(col, text=col)
    tree_pila.pack()

    tree_cola = ttk.Treeview(app, columns=tree_pila["columns"], show="headings")
    for col in tree_cola["columns"]:
        tree_cola.heading(col, text=col)
    tree_cola.pack()

    tree_lista = ttk.Treeview(app, columns=tree_pila["columns"], show="headings")
    for col in tree_lista["columns"]:
        tree_lista.heading(col, text=col)
    tree_lista.pack()

    app.mainloop()

# Ejecutar
mostrar_login()