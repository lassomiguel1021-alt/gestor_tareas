# Gestor de tareas con Montículo y Árbol AVL

Proyecto de Análisis y Diseño de Algoritmos (ADA). Sistema de productividad que gestiona
tareas con dos estructuras de datos sincronizadas:

| Estructura | Uso | Complejidad |
|---|---|---|
| Montículo binario (min-heap sobre la clave `(-prioridad, vencimiento, id)`) | Cola de prioridad: obtener/extraer la tarea más urgente | insertar y extraer O(log n), consultar O(1) |
| Árbol AVL (clave = id único) | Índice: buscar, insertar y eliminar por id con reequilibrio automático | O(log n) |

Cada tarea tiene: id único, descripción, prioridad (baja/media/alta) y fecha de vencimiento.

## Requisitos
- Python 3.9 o superior
- Tkinter (incluido en Python en Windows y macOS; en Linux: `sudo apt install python3-tk`)
- No se necesitan librerías externas.

## Cómo ejecutar
```bash
git clone [<URL-DEL-REPOSITORIO>](https://github.com/lassomiguel1021-alt/gestor_tareas.git)
cd gestor_tareas
python gui.py          # en algunos sistemas: python3 gui.py
```

## Uso de la interfaz
- **Agregar**: llena ID, descripción, prioridad y fecha (AAAA-MM-DD) y pulsa *Agregar*.
- **Buscar por ID**: escribe el id y pulsa *Buscar por ID* (consulta el AVL).
- **Actualizar**: selecciona una tarea, edita los campos y pulsa *Actualizar*.
- **Completar seleccionada**: elimina la tarea elegida del heap y del AVL.
- **Completar más prioritaria**: extrae la raíz del heap y la elimina del AVL.
- El selector *Ver ordenadas por* alterna entre orden de prioridad (heap) y orden por ID (recorrido inorden del AVL).
- La barra inferior muestra el número de tareas, la altura del AVL y las rotaciones realizadas.

## Ejecutar las pruebas
```bash
python -m unittest discover -s tests -v
```
Incluye: prueba de inserción (orden de extracción), eliminación (el heap se mantiene válido),
indexación (búsquedas aleatorias con medición de tiempo) y equilibrio (secuencia ordenada,
los 4 casos de rotación, eliminaciones).

## Estructura
```
gestor_tareas/
├── tarea.py        # modelo Tarea
├── monticulo.py    # heap binario con mapa id -> posición
├── avl.py          # árbol AVL
├── sistema.py      # une heap + AVL
├── gui.py          # interfaz Tkinter
├── tests/test_estructuras.py
└── README.md
```

## Integrantes
- JUAN DAVID RAMIREZ ARRIAGA
- ANDRES FELIPE ESCOBAR BUITRON
- MIGUEL ANGEL LASSO TRONCOSO
