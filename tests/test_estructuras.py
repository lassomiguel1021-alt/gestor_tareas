import os, random, sys, time, unittest
from datetime import date, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from avl import ArbolAVL
from monticulo import MonticuloPrioridad
from sistema import SistemaTareas
from tarea import Tarea

HOY = date(2026, 12, 8)


class PruebaInsercion(unittest.TestCase):
    def test_orden_de_extraccion(self):
        h = MonticuloPrioridad()
        h.insertar(Tarea(103, "correos", "baja", HOY))
        h.insertar(Tarea(101, "examen", "alta", HOY))
        h.insertar(Tarea(102, "utiles", "media", HOY))
        h.insertar(Tarea(104, "otra alta, vence antes", "alta", HOY - timedelta(days=1)))
        self.assertTrue(h.es_valido())
        orden = [h.extraer_maximo().id for _ in range(4)]
        self.assertEqual(orden, [104, 101, 102, 103])

    def test_orden_aleatorio_grande(self):
        h = MonticuloPrioridad()
        for i in range(500):
            h.insertar(Tarea(i, "t", random.choice(["baja", "media", "alta"]),
                             HOY + timedelta(days=random.randint(0, 30))))
        claves = [h.extraer_maximo().clave for _ in range(500)]
        self.assertEqual(claves, sorted(claves))


class PruebaEliminacion(unittest.TestCase):
    def test_estructura_se_mantiene(self):
        h = MonticuloPrioridad()
        for i in range(200):
            h.insertar(Tarea(i, "t", random.choice(["baja", "media", "alta"]), HOY))
        for _ in range(100):
            h.extraer_maximo()
            self.assertTrue(h.es_valido())
        for i in random.sample([t.id for t in h.ordenadas()], 30):   # eliminar por id
            h.eliminar(i)
            self.assertTrue(h.es_valido())

    def test_vacio(self):
        with self.assertRaises(IndexError):
            MonticuloPrioridad().extraer_maximo()


class PruebaIndexacion(unittest.TestCase):
    def test_busqueda_aleatoria_y_tiempos(self):
        n = 50_000
        avl = ArbolAVL()
        ids = random.sample(range(10 * n), n)
        for i in ids:
            avl.insertar(i, i)
        for i in random.sample(ids, 1000):
            self.assertEqual(avl.buscar(i), i)
        self.assertIsNone(avl.buscar(-1))
        t0 = time.perf_counter()
        for i in random.sample(ids, 10_000):
            avl.buscar(i)
        dt = time.perf_counter() - t0
        print(f"\n10.000 busquedas en AVL de {n} nodos: {dt*1000:.1f} ms (altura {avl.altura()})")
        self.assertLess(dt, 1.0)


class PruebaEquilibrio(unittest.TestCase):
    def test_secuencia_ordenada(self):
        avl = ArbolAVL()
        for i in range(1, 1024):          # peor caso para un BST normal
            avl.insertar(i, i)
        self.assertTrue(avl.esta_balanceado())
        self.assertLessEqual(avl.altura(), 11)   # un BST degenerado tendria 1023
        self.assertGreater(avl.rotaciones, 0)

    def test_cuatro_casos_de_rotacion(self):
        for secuencia in ([3, 2, 1], [1, 2, 3], [3, 1, 2], [1, 3, 2]):
            avl = ArbolAVL()
            for x in secuencia:
                avl.insertar(x, x)
            self.assertEqual(avl.raiz.clave, 2)
            self.assertTrue(avl.esta_balanceado())

    def test_eliminacion_mantiene_balance(self):
        avl = ArbolAVL()
        claves = list(range(1000))
        for c in claves:
            avl.insertar(c, c)
        random.shuffle(claves)
        for c in claves[:700]:
            avl.eliminar(c)
            self.assertTrue(avl.esta_balanceado())
        self.assertEqual(len(avl), 300)
        self.assertEqual([t for t in avl.inorden()], sorted(claves[700:]))

    def test_duplicados(self):
        avl = ArbolAVL(); avl.insertar(1, "a")
        with self.assertRaises(ValueError):
            avl.insertar(1, "b")


class PruebaSistema(unittest.TestCase):
    def test_ejemplo_del_enunciado(self):
        s = SistemaTareas()
        s.agregar(101, "Estudiar para el examen", "alta", HOY)
        s.agregar(102, "Comprar útiles escolares", "media", HOY)
        s.agregar(103, "Revisar correos electrónicos", "baja", HOY)
        self.assertEqual(s.mas_prioritaria().id, 101)
        self.assertEqual(s.buscar(102).descripcion, "Comprar útiles escolares")
        self.assertEqual(s.completar_mas_prioritaria().id, 101)
        self.assertIsNone(s.buscar(101))
        self.assertEqual(s.mas_prioritaria().id, 102)
        self.assertEqual(len(s.heap), len(s.indice))

    def test_sincronizacion(self):
        s = SistemaTareas()
        for i in range(100):
            s.agregar(i, "t", random.choice(["baja", "media", "alta"]), HOY)
        for i in random.sample(range(100), 40):
            s.completar(i)
        s.actualizar(next(iter(s.por_id())).id, "nueva", "alta", HOY)
        self.assertEqual(len(s.heap), len(s.indice))
        self.assertEqual({t.id for t in s.por_prioridad()}, {t.id for t in s.por_id()})
        self.assertTrue(s.heap.es_valido() and s.indice.esta_balanceado())

    def test_id_duplicado(self):
        s = SistemaTareas(); s.agregar(1, "a", "alta", HOY)
        with self.assertRaises(ValueError):
            s.agregar(1, "b", "baja", HOY)


if __name__ == "__main__":
    unittest.main(verbosity=2)
