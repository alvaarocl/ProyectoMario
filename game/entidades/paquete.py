"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import pyxel

class Paquete:
    def __init__(self, id_paquete: int, contenido: str = "vacío"):
        self._id_paquete = id_paquete
        self.__estado = "moviendo"
        self._posicion_cinta = 0
        self.__contenido = contenido
        self.piso_paquete = 0
        self.posicion_paquete_x = 512
        self.posicion_paquete_y = 220

    @property
    def id_paquete(self):
        return self._id_paquete

    @property
    def estado(self):
        return self.__estado

    @property
    def contenido(self):
        return self.__contenido

    @estado.setter
    def estado(self, nuevo_estado: str):
        estados_validos = ["moviendo", "entregado", "perdido", "fuera", "fin_cinta"]
        if nuevo_estado not in estados_validos:
            raise ValueError("Estado no valido")
        self.__estado = nuevo_estado

    @property
    def posicion_cinta(self):
        return self._posicion_cinta

    @posicion_cinta.setter
    def posicion_cinta(self, nueva_posicion: int):
        if not isinstance(nueva_posicion, int) or nueva_posicion < 0:
            raise ValueError("La posicion del paquete en la cinta debe ser entero y positivo")
        self._posicion_cinta = nueva_posicion

    def __str__(self):
        return f"El paquete {self.id_paquete}, que está {self.contenido}, está en la posición {self.posicion_cinta} "

    def update(self):
        pass

    def draw(self):
        pyxel.blt(self.posicion_paquete_x, self.posicion_paquete_y, 0, 24, 136, 16, 16, 0)
