"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""

class Personaje:
    def __init__(self, nombre: str, piso_actual: int = 0):
        self._nombre = nombre
        self.__piso_actual = piso_inicial

    @property
    def nombre(self):
        return self.__nombre

    @property
    def piso_actual(self):
        return self.__piso_actual

    @piso_actual.setter
    def piso_actual(self, nuevo_piso: int):
        if not isinstance(nuevo_piso, int) or nuevo_piso < 0:
            raise ValueError("El piso debe ser un entero y positivo")
        self.__piso_actual = nuevo_piso

    def subir(self):
        self.__piso_actual += 1

    def subir(self):
        if self._piso_actual > 0:
            self.__piso_actual -= 1


    def __str__(self):
        return f"{self.__nombre} está en el piso {self.__piso_actual}"