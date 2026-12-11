"""Modelo de datos: una tarea del sistema de productividad."""
from dataclasses import dataclass
from datetime import date

PRIORIDADES = {"baja": 1, "media": 2, "alta": 3}


@dataclass
class Tarea:
    id: int
    descripcion: str
    prioridad: str          # "baja" | "media" | "alta"
    vencimiento: date

    def __post_init__(self):
        self.prioridad = self.prioridad.lower()
        if self.prioridad not in PRIORIDADES:
            raise ValueError("La prioridad debe ser baja, media o alta")
        if not self.descripcion.strip():
            raise ValueError("La descripcion no puede estar vacia")

    @property
    def clave(self):
        """Clave del heap (min-heap): mayor prioridad primero; a igual
        prioridad, vence antes primero; a igual fecha, menor id."""
        return (-PRIORIDADES[self.prioridad], self.vencimiento.toordinal(), self.id)
