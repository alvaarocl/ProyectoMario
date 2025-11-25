"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
class Paquete:
    def __init__(self, id_paquete: int, contenido: str = "vacío"):
        self._id_paquete = id_paquete
        self._contenido = contenido
        self._posicion_cinta = 0
        self.__id_paquete = id_paquete
        self.__contenido = contenido
        self.__posicion_cinta = 0

    @property
    def id_paquete(self):
        return self.__id_paquete

    @property
    def contenido(self):
        return self.__contenido

    @property
    def posicion_cinta(self):
        return self.__posicion_cinta

    @posicion_cinta.setter
    def posicion_cinta(self, nueva_posicion: int):
        if not isinstance(nueva_posicion, int) or nueva_posicion < 0:
            raise ValueError("La posicion del paquete en la cinta debe ser entero y positivo")
        self.__posicion_cinta = nueva_posicion

    def __str__(self):
        return f"El paquete {self.id_paquete}, que está {self.contenido}, está en la posición {self.posicion_cinta} "
