"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""


class Personaje:
    def __init__(self, nombre: str, piso_actual: int = 0):
        self.__nombre = nombre
        self.__piso_actual = piso_actual

    @property
    def nombre(self):
        return self.__nombre

    @property
    def piso_actual(self):
        return self.__piso_actual

    @piso_actual.setter
    def piso_actual(self, nuevo_piso: int):
        # Validación de tipo y valor
        if isinstance(nuevo_piso, int) and nuevo_piso >= 0:
            self.__piso_actual = nuevo_piso
        # Si no es válido, no hacemos nada (evitamos el else: pass o raise para no parar el juego)

    def subir(self):
        """Aumenta un piso."""
        self.__piso_actual += 1

    def bajar(self):
        """Disminuye un piso si no estamos en el suelo."""
        if self.__piso_actual > 0:
            self.__piso_actual -= 1

    def __str__(self):
        return f"{self.__nombre} está en el piso {self.__piso_actual}"