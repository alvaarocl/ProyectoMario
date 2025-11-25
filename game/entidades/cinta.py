"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
from paquete import Paquete
import random

class Cinta:
    def __init__(self, id_cinta: int, tipo: str, velocidad: float):
        self._id_cinta = id_cinta
        self._velocidad = self._calcular_valocidad(dificultad)
        self._paquetes = []            # Lista de objetos Paquete

    @property
    def id(self):
        return self._id_cinta

    @property
    def velocidad(self):
        return self._velocidad

    @property
    def paquetes(self):
        return self._paquetes

    def _calcular_velocidad(self, dificultad):
        if dificultad.lower() == "facil":
            return 1

        if dificultad.lower() == "medio":
            return 1 if self._id % 2 == 0 else 1.5

        if dificultad.lower() == "extremo":
            return 1.5 if self._id % 2 == 0 else 2

        if dificultad.lower() == "crazy":
            return random.choice([1, 2])

        raise ValueError("Dificultad inválida")

    def agregar_paquete(self, paquete: Paquete):
        if not isinstance(paquete, Paquete):
            raise TypeError("Solo se pueden agregar objetos de tipo Paquete")
        self.__paquetes.append(paquete)

    def quitar_paquete(self, paquete: Paquete):
        if paquete in self.__paquetes:
            self.__paquetes.remove(paquete)

    def __str__(self):
        return f"Cinta {self.__id_cinta} ({self.__tipo}) lleva {len(self.__paquetes)} paquetes"
