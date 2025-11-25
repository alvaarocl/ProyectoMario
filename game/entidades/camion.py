"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
class Camion:
    def __init__(self,capacidad, x=200, y=150): #hay que ver las posiciones reales
        self.capacidad_max = capacidad
        self.x = x
        self.y = y
        self.cargados = []

    @property
    def capacidad_max(self):
        return self.__capacidad_max

    @capacidad_max.setter
    def capacidad_max(self, valor):
        if valor <= 0:
            raise ValueError("La capacidad debe ser mayor que 0")
        elif type(valor) != int:
            raise ValueError("La capacidad debe ser un numero entero")
        self.__capacidad_max = valor

    def cargar_paquete(self, paquete):
        cargados = False
        if len(self.cargados) < self.capacidad_max:
            self.cargados.append(paquete)
            cargados = True
        return cargados

    def esta_lleno(self):
        return len(self.cargados) >= self.capacidad_max

    def vaciar(self):
        self.cargados.clear()

