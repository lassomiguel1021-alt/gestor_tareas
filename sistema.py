"""Une el montículo y el AVL: ambas estructuras se mantienen sincronizadas."""
from datetime import date
from avl import ArbolAVL
from monticulo import MonticuloPrioridad
from tarea import Tarea


class SistemaTareas:
    def __init__(self):
        self.heap = MonticuloPrioridad()
        self.indice = ArbolAVL()

    def __len__(self):
        return len(self.indice)

    def agregar(self, id_: int, descripcion: str, prioridad: str, vencimiento: date) -> Tarea:
        if id_ in self.indice:
            raise ValueError(f"Ya existe una tarea con id {id_}")
        t = Tarea(id_, descripcion, prioridad, vencimiento)
        self.indice.insertar(id_, t)
        self.heap.insertar(t)
        return t

    def buscar(self, id_: int):
        return self.indice.buscar(id_)

    def mas_prioritaria(self):
        return self.heap.ver_maximo() if len(self.heap) else None

    def completar_mas_prioritaria(self) -> Tarea:
        t = self.heap.extraer_maximo()
        self.indice.eliminar(t.id)
        return t

    def completar(self, id_: int) -> Tarea:
        t = self.indice.buscar(id_)
        if t is None:
            raise KeyError(id_)
        self.heap.eliminar(id_)
        self.indice.eliminar(id_)
        return t

    def actualizar(self, id_: int, descripcion: str, prioridad: str, vencimiento: date) -> Tarea:
        if self.indice.buscar(id_) is None:
            raise KeyError(id_)
        nueva = Tarea(id_, descripcion, prioridad, vencimiento)
        self.heap.reemplazar(nueva)
        self.indice.eliminar(id_)
        self.indice.insertar(id_, nueva)
        return nueva

    def por_id(self):
        return self.indice.inorden()

    def por_prioridad(self):
        return self.heap.ordenadas()
