"""Montículo binario (min-heap sobre Tarea.clave) = cola de prioridad.

Se guarda un diccionario id -> posicion para poder eliminar una tarea
arbitraria por id en O(log n) (necesario al completar una tarea concreta).
"""
from tarea import Tarea


class MonticuloPrioridad:
    def __init__(self):
        self._a: list[Tarea] = []
        self._pos: dict[int, int] = {}

    def __len__(self):
        return len(self._a)

    def __contains__(self, id_):
        return id_ in self._pos

    def _intercambiar(self, i, j):
        a = self._a
        a[i], a[j] = a[j], a[i]
        self._pos[a[i].id] = i
        self._pos[a[j].id] = j

    def _subir(self, i):
        while i > 0:
            p = (i - 1) // 2
            if self._a[i].clave < self._a[p].clave:
                self._intercambiar(i, p)
                i = p
            else:
                break

    def _bajar(self, i):
        n = len(self._a)
        while True:
            izq, der, m = 2 * i + 1, 2 * i + 2, i
            if izq < n and self._a[izq].clave < self._a[m].clave:
                m = izq
            if der < n and self._a[der].clave < self._a[m].clave:
                m = der
            if m == i:
                break
            self._intercambiar(i, m)
            i = m

    def insertar(self, t: Tarea):          # O(log n)
        if t.id in self._pos:
            raise ValueError(f"Ya existe una tarea con id {t.id}")
        self._a.append(t)
        self._pos[t.id] = len(self._a) - 1
        self._subir(len(self._a) - 1)

    def ver_maximo(self) -> Tarea:         # O(1)
        if not self._a:
            raise IndexError("El monticulo esta vacio")
        return self._a[0]

    def extraer_maximo(self) -> Tarea:     # O(log n)
        if not self._a:
            raise IndexError("El monticulo esta vacio")
        return self.eliminar(self._a[0].id)

    def eliminar(self, id_: int) -> Tarea:  # O(log n)
        if id_ not in self._pos:
            raise KeyError(id_)
        i = self._pos[id_]
        ultimo = len(self._a) - 1
        if i != ultimo:
            self._intercambiar(i, ultimo)
        t = self._a.pop()
        del self._pos[id_]
        if i < len(self._a):
            self._subir(i)
            self._bajar(i)
        return t

    def reemplazar(self, t: Tarea):
        """Actualiza una tarea existente (misma id) y restaura el heap."""
        self.eliminar(t.id)
        self.insertar(t)

    def es_valido(self) -> bool:
        """Comprueba la propiedad de heap (para las pruebas)."""
        for i in range(1, len(self._a)):
            if self._a[i].clave < self._a[(i - 1) // 2].clave:
                return False
        return all(self._pos[t.id] == i for i, t in enumerate(self._a))

    def ordenadas(self) -> list[Tarea]:
        """Tareas en orden de extraccion, sin modificar el heap."""
        return sorted(self._a, key=lambda t: t.clave)
