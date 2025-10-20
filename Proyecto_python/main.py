import os
import shutil
from tkinterdnd2 import TkinterDnD, DND_FILES
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from datetime import datetime
from models.sala import SalaComun, SalaVIP, SalaSuperVIP
from services.gestion_reserva import GestionReservas
from models.pelicula import Pelicula
from models.cliente import Cliente
from models.reservas import Reservas
from models.imagenes import Image
from services import cliente_service, reserva_service, pelicula_service

class ScrollableFrame(ttk.Frame):
    def __init__(self, container, *args, **kwargs):
        super().__init__(container, *args, **kwargs)

        canvas = tk.Canvas(self)
        scrollbar = ttk.Scrollbar(self, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )

        window = canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
class CineApp:
    def __init__(self, frame):
        self.root = frame
        self.root.title("Cine POO 🎬")
        self.root.resizable(True, True)

        scroll_frame = ScrollableFrame(frame)
        scroll_frame.pack(fill="both", expand=True)
        frame = scroll_frame.scrollable_frame
        
        # Gestor de reservas
        self.gestion = GestionReservas()

        # Diccionario de salas
        self.salas = {
            "Común": SalaComun(1, 10, id=1),
            "VIP": SalaVIP(2, 6, id=2),
            "Super VIP": SalaSuperVIP(3, 4, id=3)
        }

        # ---- Lista de películas ----
        self.peliculas = {
            "Avatar 3": Pelicula(
                "Avatar 3", 180, "Ciencia Ficción", "PG-13",
                {datetime(2025, 9, 10).date(): "imagenes/avatar_estreno.png"},id=1),
            
            "Matrix 5": Pelicula(
                "Matrix 5", 150, "Acción", "R",
                {datetime(2025, 9, 12).date(): "imagenes/matrix.png"}, id=2)
        
        }

        # Agregar funciones
        self.peliculas["Avatar 3"].agregar_funcion(self.salas["Común"], datetime(2025, 9, 10, 20, 0))
        self.peliculas["Matrix 5"].agregar_funcion(self.salas["VIP"], datetime(2025, 9, 12, 22, 0))


        # ---- Sección cliente ----
        tk.Label(frame, text="Nombre del cliente:").pack()
        self.entry_cliente = tk.Entry(frame)
        self.entry_cliente.pack()

        tk.Label(frame, text="Email del cliente:").pack()
        self.entry_email = tk.Entry(frame)
        self.entry_email.pack()

        tk.Label(frame, text="Teléfono del cliente:").pack()
        self.entry_telefono = tk.Entry(frame)
        self.entry_telefono.pack()


        # ---- Películas (botones con imágenes) ----
        tk.Label(frame, text="Selecciona una película:").pack(pady=10)
        frame_peliculas = tk.Frame(frame)
        frame_peliculas.pack()

        for titulo, peli in self.peliculas.items():
            img_tk = peli.obtener_imagen(list(peli.imagenes_por_fecha.keys())[0])
            if img_tk:
                btn = tk.Button(frame_peliculas, image=img_tk, command=lambda t=titulo: self.seleccionar_pelicula(t))
                btn.image = img_tk
                btn.pack(side="left", padx=10)

        # ---- Datos seleccionados ----
        self.label_info = tk.Label(frame, text="(ninguna película seleccionada)")
        self.label_info.pack(pady=10)

        # Fecha y hora disponibles
        tk.Label(frame, text="Elige fecha y hora:").pack()
        self.funcion_var = tk.StringVar(value="")
        self.optionmenu_funciones = tk.OptionMenu(frame, self.funcion_var, "")
        self.optionmenu_funciones.pack(pady=5)

        # Sala seleccionada
        tk.Label(frame, text="Tipo de Sala:").pack()
        self.sala_var = tk.StringVar(value="Común")
        tk.OptionMenu(frame, self.sala_var, *self.salas.keys()).pack()

        # ---- Grilla de asientos ----
        self.frame_asientos = tk.Frame(frame)
        self.frame_asientos.pack(pady=10)

        # Botón reservar
        tk.Button(frame, text="Reservar 🎟️", command=self.crear_reserva).pack(pady=10)

        # Mostrar reservas actuales
        tk.Button(frame, text="Ver reservas 📋", command=self.mostrar_reservas).pack()

    def seleccionar_pelicula(self, titulo):
        """Carga la película seleccionada y muestra sus datos y funciones."""
        self.pelicula_seleccionada = self.peliculas[titulo]
        self.label_info.config(text=str(self.pelicula_seleccionada))

        # Actualizar funciones
        funciones = [
            f["fecha_hora"].strftime("%d/%m/%Y %H:%M")
            for f in self.pelicula_seleccionada.funciones
        ]
        if funciones:
            self.funcion_var.set(funciones[0])
            menu = self.optionmenu_funciones["menu"]
            menu.delete(0, "end")
            for f in funciones:
                menu.add_command(label=f, command=lambda v=f: self.funcion_var.set(v))

        # Dibujar asientos de la salas
        self.dibujar_asientos(self.salas[self.sala_var.get()])

    def dibujar_asientos(self, sala):
        for widget in self.frame_asientos.winfo_children():
            widget.destroy()

        self.asiento_seleccionado = None
        cols = 5  # asientos por fila

        ocupados = []
        if hasattr(self, "pelicula_seleccionada") and self.funcion_var.get():
            fecha = datetime.strptime(self.funcion_var.get(), "%d/%m/%Y %H:%M")
        # cerrar correctamente los paréntesis
            ocupados = reserva_service.obtener_asientos_ocupados(
                self.pelicula_seleccionada.id, sala.id, fecha
        )
        for i in range(sala.capacidad):
            ocupado = (i + 1) in ocupados
            btn = tk.Button(
                self.frame_asientos,
                text=str(i + 1),
                width=4,
                bg="red" if ocupado else "green",
                state="disabled" if ocupado else "normal",
                command=lambda n=i + 1: self.seleccionar_asiento(n)
            )
            btn.grid(row=i // cols, column=i % cols, padx=5, pady=5)

    
    def seleccionar_asiento(self, numero):
        """Guarda el asiento elegido por el usuario."""
        self.asiento_seleccionado = numero
        messagebox.showinfo("Asiento seleccionado", f"Elegiste el asiento {numero}")

    def crear_reserva(self):
        if not hasattr(self, "pelicula_seleccionada"):
            messagebox.showerror("Error", "Primero selecciona una película")
            return
        nombre_cliente = self.entry_cliente.get()
        email_cliente = self.entry_email.get()      # <-- siempre definido
        telefono_cliente = self.entry_telefono.get()
        nombre_cliente = self.entry_cliente.get()
        if not nombre_cliente:
            messagebox.showerror("Error", "Debes ingresar un nombre de cliente")
            return
        if not email_cliente:
            email_cliente = ""
        if not telefono_cliente:
            telefono_cliente = ""
        if not self.asiento_seleccionado:
            messagebox.showerror("Error", "Debes elegir un asiento en la grilla")
            return
        
        tipo_sala = self.sala_var.get()
        sala = self.salas[tipo_sala]

        try:
            fecha = datetime.strptime(self.funcion_var.get(), "%d/%m/%Y %H:%M")
        except ValueError:
            messagebox.showerror("Error", "Selecciona una función válida")
            return

    # --- Cliente persistente ---
        cliente_db = cliente_service.obtener_cliente_por_nombre(nombre_cliente)
        if cliente_db:
            cliente_id = cliente_db["id"]
        else:
            cliente_id = cliente_service.crear_cliente(nombre_cliente, email_cliente, telefono_cliente)
    # --- Reserva persistente ---


        reserva_id = reserva_service.crear_reserva(
            cliente_id,
            sala.id,
            self.pelicula_seleccionada.id,
            self.asiento_seleccionado,
            fecha
        )

    # --- Actualizar asientos en memoria para la interfaz ---
        for f in self.pelicula_seleccionada.funciones:
            if f["fecha_hora"] == fecha:
                f["asientos_ocupados"].append(self.asiento_seleccionado)
                break

        messagebox.showinfo("Éxito", f"Reserva confirmada para {nombre_cliente} en asiento {self.asiento_seleccionado}")
        self.dibujar_asientos(sala)
    
    def mostrar_reservas(self):
        reservas = reserva_service.obtener_reservas()  # Traemos las reservas desde la DB
        if not reservas:
            messagebox.showinfo("Reservas", "No hay reservas todavía")
            return
        
        texto = ""
        for r in reservas:
            texto += (f"{r['cliente_nombre']} ({r['cliente_email']}) - "
                      f"{r['pelicula_titulo']} - Sala {r['sala_tipo']} - "
                      f"Asiento {r['asiento']} - Fecha {r['fecha_hora'].strftime('%d/%m/%Y %H:%M')}\n")
        messagebox.showinfo("Reservas actuales", texto)
class MenuInicial:
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Sistema de Cine - Menú Principal")
        self.root.geometry("400x300")
        self.root.configure(bg="#202020")

        ttk.Label(
            root, text="Bienvenido al Cine POO 🎟️",
            font=("Helvetica", 16, "bold"), background="#202020", foreground="white"
        ).pack(pady=40)

        ttk.Button(root, text="👤 Entrar como Usuario", command=self.abrir_usuario).pack(pady=10, ipadx=10, ipady=5)
        ttk.Button(root, text="👨‍💼 Entrar como Empleado", command=self.abrir_empleado).pack(pady=10, ipadx=10, ipady=5)
        ttk.Button(root, text="❌ Salir", command=root.destroy).pack(pady=10)

    def abrir_usuario(self):
        ventana_usuario = tk.Toplevel(self.root)
        CineApp(ventana_usuario)

    def abrir_empleado(self):
        ventana_empleado = tk.Toplevel(self.root)
        PanelEmpleado(ventana_empleado)  # <-- tu panel de agregar películas




# ---------- PANEL DEL EMPLEADO ----------
class PanelEmpleado:
    def __init__(self, root):
        self.root = root
        self.root.title("👨‍💼 Panel del Empleado")
        self.root.geometry("900x700")

        # -------------------- SECCIÓN RESERVAS --------------------
        ttk.Label(root, text="Reservas Registradas", font=("Helvetica", 14, "bold")).pack(pady=5)

        self.tree_reservas = ttk.Treeview(root, columns=("Cliente", "Pelicula", "Sala", "Asiento", "Fecha"), show="headings", height=6)
        for col, text in [("Cliente", "Cliente"), ("Pelicula", "Película"), ("Sala", "Sala"), ("Asiento", "Asiento"), ("Fecha", "Fecha/Hora")]:
            self.tree_reservas.heading(col, text=text)
        self.tree_reservas.pack(fill="x", padx=10, pady=5)

        ttk.Button(root, text="🔄 Actualizar reservas", command=self.cargar_reservas).pack(pady=5)

        # -------------------- SECCIÓN AGREGAR PELÍCULA --------------------
        ttk.Label(root, text="Agregar Película", font=("Helvetica", 14, "bold")).pack(pady=10)

        frame_agregar = tk.Frame(root)
        frame_agregar.pack(pady=5)

        tk.Label(frame_agregar, text="Título:").grid(row=0, column=0, sticky="e")
        self.entry_titulo = tk.Entry(frame_agregar)
        self.entry_titulo.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(frame_agregar, text="Duración (min):").grid(row=1, column=0, sticky="e")
        self.entry_duracion = tk.Entry(frame_agregar)
        self.entry_duracion.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(frame_agregar, text="Género:").grid(row=2, column=0, sticky="e")
        self.entry_genero = tk.Entry(frame_agregar)
        self.entry_genero.grid(row=2, column=1, padx=5, pady=2)

        tk.Label(frame_agregar, text="Arrastra la imagen aquí:").grid(row=3, column=0, columnspan=2, pady=5)
        self.frame_imagen = tk.Label(frame_agregar, text="Zona de arrastre", bg="lightgray", width=40, height=5)
        self.frame_imagen.grid(row=4, column=0, columnspan=2, pady=5)

        self.frame_imagen.drop_target_register(DND_FILES)
        self.frame_imagen.dnd_bind('<<Drop>>', self.obtener_archivo)
        self.ruta_imagen = None

        tk.Button(frame_agregar, text="Guardar película", command=self.guardar_pelicula).grid(row=5, column=0, columnspan=2, pady=5)

        # -------------------- SECCIÓN ELIMINAR PELÍCULA --------------------
        ttk.Label(root, text="Películas Cargadas", font=("Helvetica", 14, "bold")).pack(pady=10)

        self.tree_peliculas = ttk.Treeview(root, columns=("ID", "Título", "Duración", "Género", "Imagen"), show="headings", height=6)
        for col, text in [("ID", "ID"), ("Título", "Título"), ("Duración", "Duración"), ("Género", "Género"), ("Imagen", "Imagen")]:
            self.tree_peliculas.heading(col, text=text)
        self.tree_peliculas.pack(fill="x", padx=10, pady=5)

        tk.Button(root, text="❌ Eliminar película seleccionada", command=self.eliminar_pelicula).pack(pady=5)
        tk.Button(root, text="🔄 Actualizar películas", command=self.cargar_peliculas).pack(pady=5)

        # Cargar datos iniciales
        self.cargar_reservas()
        self.cargar_peliculas()

    # -------------------- MÉTODOS --------------------
    def cargar_reservas(self):
        for item in self.tree_reservas.get_children():
            self.tree_reservas.delete(item)

        reservas = reserva_service.obtener_reservas()
        for r in reservas:
            self.tree_reservas.insert("", "end", values=(
                f"{r['cliente_nombre']} ({r['cliente_email']})",
                r["pelicula_titulo"],
                r["sala_tipo"],
                r["asiento"],
                r["fecha_hora"].strftime("%d/%m/%Y %H:%M")
            ))

    def obtener_archivo(self, event):
        self.ruta_imagen = event.data.strip('{}')  # event.data puede venir con {}
        self.frame_imagen.config(text=self.ruta_imagen)

    def guardar_pelicula(self):
        titulo = self.entry_titulo.get()
        duracion = self.entry_duracion.get()
        genero = self.entry_genero.get()

        if not titulo or not duracion or not genero or not self.ruta_imagen:
            messagebox.showerror("Error", "Completa todos los campos y arrastra la imagen")
            return

        pelicula_service.crear_pelicula(titulo, duracion, genero, self.ruta_imagen)
        messagebox.showinfo("Éxito", "Película agregada correctamente")
        self.entry_titulo.delete(0, tk.END)
        self.entry_duracion.delete(0, tk.END)
        self.entry_genero.delete(0, tk.END)
        self.frame_imagen.config(text="Zona de arrastre")
        self.ruta_imagen = None
        self.cargar_peliculas()

    def cargar_peliculas(self):
        for item in self.tree_peliculas.get_children():
            self.tree_peliculas.delete(item)

        peliculas = pelicula_service.obtener_peliculas()
        for p in peliculas:
            self.tree_peliculas.insert("", "end", values=(p["id"], p["titulo"], p["duracion"], p["genero"], p["imagen"]))

    def eliminar_pelicula(self):
        seleccion = self.tree_peliculas.selection()
        if not seleccion:
            messagebox.showwarning("Atención", "Selecciona una película para eliminar")
            return

        pelicula_id = self.tree_peliculas.item(seleccion[0])["values"][0]
        confirm = messagebox.askyesno("Confirmar", "¿Seguro que deseas eliminar esta película?")
        if confirm:
            pelicula_service.eliminar_pelicula(pelicula_id)
            messagebox.showinfo("Éxito", "Película eliminada")
            self.cargar_peliculas()

# Ejecutar
if __name__ == "__main__":
    root = tk.Tk()
    app = MenuInicial(root)
    root.mainloop() 