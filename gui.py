"""Interfaz gráfica (Tkinter) del gestor de tareas. Ejecutar: python gui.py"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import date, datetime

from sistema import SistemaTareas


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestor de tareas - Heap + AVL")
        self.geometry("860x520")
        self.sistema = SistemaTareas()
        self.vista = tk.StringVar(value="prioridad")
        self._construir()
        self._cargar_ejemplo()
        self.refrescar()

    # ---------- construccion de la interfaz ----------
    def _construir(self):
        form = ttk.LabelFrame(self, text="Tarea")
        form.pack(fill="x", padx=10, pady=8)

        self.v_id = tk.StringVar()
        self.v_desc = tk.StringVar()
        self.v_prio = tk.StringVar(value="media")
        self.v_fecha = tk.StringVar(value=date.today().isoformat())

        ttk.Label(form, text="ID:").grid(row=0, column=0, padx=4, pady=4, sticky="e")
        ttk.Entry(form, textvariable=self.v_id, width=8).grid(row=0, column=1, padx=4)
        ttk.Label(form, text="Descripción:").grid(row=0, column=2, padx=4, sticky="e")
        ttk.Entry(form, textvariable=self.v_desc, width=36).grid(row=0, column=3, padx=4)
        ttk.Label(form, text="Prioridad:").grid(row=1, column=0, padx=4, pady=4, sticky="e")
        ttk.Combobox(form, textvariable=self.v_prio, values=["baja", "media", "alta"],
                     width=7, state="readonly").grid(row=1, column=1, padx=4)
        ttk.Label(form, text="Vence (AAAA-MM-DD):").grid(row=1, column=2, padx=4, sticky="e")
        ttk.Entry(form, textvariable=self.v_fecha, width=14).grid(row=1, column=3, padx=4, sticky="w")

        botones = ttk.Frame(self)
        botones.pack(fill="x", padx=10)
        for texto, cmd in [("Agregar", self.agregar),
                           ("Actualizar", self.actualizar),
                           ("Buscar por ID", self.buscar),
                           ("Completar seleccionada", self.completar_sel),
                           ("Completar más prioritaria", self.completar_top)]:
            ttk.Button(botones, text=texto, command=cmd).pack(side="left", padx=3, pady=4)

        vista = ttk.Frame(self)
        vista.pack(fill="x", padx=10)
        ttk.Label(vista, text="Ver ordenadas por:").pack(side="left")
        for txt, val in [("Prioridad (heap)", "prioridad"), ("ID (AVL inorden)", "id")]:
            ttk.Radiobutton(vista, text=txt, value=val, variable=self.vista,
                            command=self.refrescar).pack(side="left", padx=6)

        cols = ("id", "descripcion", "prioridad", "vencimiento")
        self.tabla = ttk.Treeview(self, columns=cols, show="headings", height=12)
        for c, w in zip(cols, (70, 420, 90, 110)):
            self.tabla.heading(c, text=c.capitalize())
            self.tabla.column(c, width=w, anchor="w")
        self.tabla.pack(fill="both", expand=True, padx=10, pady=6)
        self.tabla.bind("<<TreeviewSelect>>", self._seleccion)

        self.estado = tk.StringVar()
        ttk.Label(self, textvariable=self.estado, relief="sunken", anchor="w").pack(fill="x")

    def _cargar_ejemplo(self):
        hoy = date.today()
        self.sistema.agregar(101, "Estudiar para el examen", "alta", hoy)
        self.sistema.agregar(102, "Comprar útiles escolares", "media", hoy)
        self.sistema.agregar(103, "Revisar correos electrónicos", "baja", hoy)

    # ---------- utilidades ----------
    def _leer_form(self):
        try:
            id_ = int(self.v_id.get())
        except ValueError:
            raise ValueError("El ID debe ser un número entero")
        try:
            fecha = datetime.strptime(self.v_fecha.get().strip(), "%Y-%m-%d").date()
        except ValueError:
            raise ValueError("La fecha debe tener formato AAAA-MM-DD")
        return id_, self.v_desc.get(), self.v_prio.get(), fecha

    def _ejecutar(self, accion, mensaje_ok=None):
        try:
            res = accion()
        except (ValueError, KeyError, IndexError) as e:
            msg = f"No existe una tarea con ese ID" if isinstance(e, KeyError) else str(e)
            if isinstance(e, IndexError):
                msg = "No hay tareas pendientes"
            messagebox.showerror("Error", msg)
            return None
        self.refrescar()
        if mensaje_ok:
            self.estado.set(mensaje_ok(res) + "   |   " + self._info())
        return res

    def _info(self):
        return (f"Tareas: {len(self.sistema)}   Altura AVL: {self.sistema.indice.altura()}   "
                f"Rotaciones AVL: {self.sistema.indice.rotaciones}")

    def refrescar(self):
        self.tabla.delete(*self.tabla.get_children())
        tareas = (self.sistema.por_prioridad() if self.vista.get() == "prioridad"
                  else self.sistema.por_id())
        for t in tareas:
            self.tabla.insert("", "end", iid=str(t.id),
                              values=(t.id, t.descripcion, t.prioridad, t.vencimiento.isoformat()))
        self.estado.set(self._info())

    def _seleccion(self, _evento=None):
        sel = self.tabla.selection()
        if sel:
            t = self.sistema.buscar(int(sel[0]))
            if t:
                self.v_id.set(str(t.id)); self.v_desc.set(t.descripcion)
                self.v_prio.set(t.prioridad); self.v_fecha.set(t.vencimiento.isoformat())

    # ---------- acciones ----------
    def agregar(self):
        self._ejecutar(lambda: self.sistema.agregar(*self._leer_form()),
                       lambda t: f"Tarea {t.id} agregada")

    def actualizar(self):
        self._ejecutar(lambda: self.sistema.actualizar(*self._leer_form()),
                       lambda t: f"Tarea {t.id} actualizada")

    def buscar(self):
        def accion():
            id_ = int(self.v_id.get())
            t = self.sistema.buscar(id_)
            if t is None:
                raise KeyError(id_)
            return t
        t = self._ejecutar(accion)
        if t:
            self.tabla.selection_set(str(t.id))
            self.tabla.see(str(t.id))
            self.estado.set(f"Encontrada: [{t.id}] {t.descripcion} ({t.prioridad}, vence {t.vencimiento})")

    def completar_sel(self):
        sel = self.tabla.selection()
        if not sel:
            messagebox.showinfo("Completar", "Selecciona una tarea de la tabla")
            return
        self._ejecutar(lambda: self.sistema.completar(int(sel[0])),
                       lambda t: f"Completada: [{t.id}] {t.descripcion}")

    def completar_top(self):
        self._ejecutar(self.sistema.completar_mas_prioritaria,
                       lambda t: f"Completada la más prioritaria: [{t.id}] {t.descripcion}")


if __name__ == "__main__":
    App().mainloop()
