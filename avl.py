"""Árbol AVL que indexa objetos por un identificador único."""


class Nodo:
    __slots__ = ("clave", "valor", "izq", "der", "altura")

    def __init__(self, clave, valor):
        self.clave, self.valor = clave, valor
        self.izq = self.der = None
        self.altura = 1


def _alt(n):
    return n.altura if n else 0


def _fb(n):
    """Factor de balance = altura(izq) - altura(der)."""
    return _alt(n.izq) - _alt(n.der) if n else 0


def _actualizar(n):
    n.altura = 1 + max(_alt(n.izq), _alt(n.der))


class ArbolAVL:
    def __init__(self):
        self.raiz = None
        self.tamano = 0
        self.rotaciones = 0     # contador, util para demostrar el reequilibrio

    def __len__(self):
        return self.tamano

    # ---------- rotaciones ----------
    def _rot_der(self, y):
        x = y.izq
        y.izq, x.der = x.der, y
        _actualizar(y); _actualizar(x)
        self.rotaciones += 1
        return x

    def _rot_izq(self, x):
        y = x.der
        x.der, y.izq = y.izq, x
        _actualizar(x); _actualizar(y)
        self.rotaciones += 1
        return y

    def _balancear(self, n):
        _actualizar(n)
        fb = _fb(n)
        if fb > 1:                          # pesado a la izquierda
            if _fb(n.izq) < 0:              # caso izquierda-derecha
                n.izq = self._rot_izq(n.izq)
            return self._rot_der(n)
        if fb < -1:                         # pesado a la derecha
            if _fb(n.der) > 0:              # caso derecha-izquierda
                n.der = self._rot_der(n.der)
            return self._rot_izq(n)
        return n

    # ---------- insercion ----------
    def insertar(self, clave, valor):       # O(log n)
        self.raiz = self._ins(self.raiz, clave, valor)

    def _ins(self, n, clave, valor):
        if n is None:
            self.tamano += 1
            return Nodo(clave, valor)
        if clave < n.clave:
            n.izq = self._ins(n.izq, clave, valor)
        elif clave > n.clave:
            n.der = self._ins(n.der, clave, valor)
        else:
            raise ValueError(f"Clave duplicada: {clave}")
        return self._balancear(n)

    # ---------- busqueda ----------
    def buscar(self, clave):                # O(log n)
        n = self.raiz
        while n:
            if clave == n.clave:
                return n.valor
            n = n.izq if clave < n.clave else n.der
        return None

    def __contains__(self, clave):
        return self.buscar(clave) is not None

    # ---------- eliminacion ----------
    def eliminar(self, clave):              # O(log n)
        self.raiz = self._del(self.raiz, clave)

    def _del(self, n, clave):
        if n is None:
            raise KeyError(clave)
        if clave < n.clave:
            n.izq = self._del(n.izq, clave)
        elif clave > n.clave:
            n.der = self._del(n.der, clave)
        else:
            if n.izq is None or n.der is None:
                self.tamano -= 1
                return n.izq or n.der
            suc = n.der                     # sucesor inorden
            while suc.izq:
                suc = suc.izq
            n.clave, n.valor = suc.clave, suc.valor
            n.der = self._del_min(n.der)
            self.tamano -= 1
        return self._balancear(n)

    def _del_min(self, n):
        if n.izq is None:
            return n.der
        n.izq = self._del_min(n.izq)
        return self._balancear(n)

    # ---------- utilidades ----------
    def altura(self):
        return _alt(self.raiz)

    def inorden(self):
        """Valores ordenados por clave."""
        res, pila, n = [], [], self.raiz
        while pila or n:
            while n:
                pila.append(n)
                n = n.izq
            n = pila.pop()
            res.append(n.valor)
            n = n.der
        return res

    def esta_balanceado(self):
        """Verifica |fb| <= 1 y alturas correctas en todo el arbol."""
        def rec(n):
            if n is None:
                return 0, True
            hi, oki = rec(n.izq)
            hd, okd = rec(n.der)
            ok = oki and okd and abs(hi - hd) <= 1 and n.altura == 1 + max(hi, hd)
            return 1 + max(hi, hd), ok
        return rec(self.raiz)[1]
