"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
from game.entidades.paquete import Paquete


class Cinta:
    def __init__(self, id_cinta: int, tipo: str, velocidad: float):
        # Atributos privados estrictos (doble guion)
        self.__id_cinta = id_cinta
        self.__tipo = tipo
        self.__velocidad = velocidad
        self.__paquetes = []  # Lista para guardar objetos Paquete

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
        """
        Agrega un paquete a la cinta solo si es una instancia válida.
        No usamos 'pass', simplemente el if filtra la acción.
        """
        if isinstance(paquete, Paquete):
            self.__paquetes.append(paquete)

    def quitar_paquete(self, paquete: Paquete):
        """
        Elimina el paquete de la lista si existe en ella.
        """
        if paquete in self.__paquetes:
            self.__paquetes.remove(paquete)

    def actualizar_movimiento(self):
        """
        Avanza la posición de todos los paquetes sobre la cinta.
        """
        for paquete in self.__paquetes:
            # Sumamos la velocidad de la cinta a la posición del paquete
            nueva_posicion = paquete.posicion_cinta + self.__velocidad

            # Actualizamos la posición usando el setter del paquete
            paquete.posicion_cinta = int(nueva_posicion)

    def __str__(self):
        cantidad = len(self.__paquetes)
        return f"Cinta {self.__id_cinta} ({self.__tipo}): Vel {self.__velocidad}, Paquetes: {cantidad}"
