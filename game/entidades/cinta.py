"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
from paquete import Paquete

class Cinta:
    def __init__(self, id_cinta: int, tipo: str, velocidad: float):
        self.__id_cinta = id_cinta
        self.__tipo = tipo              #par, impar, cinta0
        self.__velocidad = velocidad
        self.__paquetes = []            # Lista de objetos Paquete

    @property
    def id(self):
        return self.__id_cinta

    @property
    def tipo(self):
        return self.__tipo

    @property
    def velocidad(self):
        return self.__velocidad

    @property
    def paquetes(self):
        return self.__paquetes

    def agregar_paquete(self, paquete: Paquete):
        if not isinstance(paquete, Paquete):
            raise TypeError("Solo se pueden agregar objetos de tipo Paquete")
        self.__paquetes.append(paquete)

    def quitar_paquete(self, paquete: Paquete):
        if paquete in self.__paquetes:
            self.__paquetes.remove(paquete)

    def __str__(self):
        return f"Cinta {self.__id_cinta} ({self.__tipo}) lleva {len(self.__paquetes)} paquetes"
