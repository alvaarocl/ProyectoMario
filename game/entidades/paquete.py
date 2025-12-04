"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""
import pyxel

class Paquete:
    def __init__(self, id_paquete: int, contenido: str = "vacío"):
        self._id_paquete = id_paquete
        self.cinta_actual = 0          # índice de la cinta en la que está
        self.piso_paquete = 0          # piso lógico (0,1,2...) donde está el paquete
        self.__estado = "moviendo"     # "moviendo", "fin_cinta", "entregado", "perdido", "fuera"
        self.__contenido = contenido

        # Estas posiciones se ajustan desde Juego al colocarlo en la cinta
        self.posicion_paquete_x = 0
        self.posicion_paquete_y = 0

        self.vel_caida = 0

        self.animacion = 0
        self.animacion_max = 6

        self.paquete_sprite = [(24, 136), (24, 112), (48, 112), (72, 112), (96, 112), (120, 112)]

    @property
    def id_paquete(self):
        return self._id_paquete

    @property
    def estado(self):
        return self.__estado

    @estado.setter
    def estado(self, nuevo_estado: str):
        estados_validos = ["moviendo", "entregado", "perdido", "fuera", "fin_cinta","spawn", "fin_spawn", "invisible"]
        if nuevo_estado not in estados_validos:
            raise ValueError("Estado no valido")
        self.__estado = nuevo_estado

    @property
    def contenido(self):
        return self.__contenido

    def __str__(self):
        return f"Paquete {self.id_paquete}: estado={self.estado}, cinta={self.cinta_actual}, piso={self.piso_paquete}, x={self.posicion_paquete_x}, y={self.posicion_paquete_y}"

    def update(self):
        # De momento no hace nada; la cinta mueve el paquete
        pass

    def draw(self):
        if self.estado == "invisible":
            return

        u, v = self.paquete_sprite[self.animacion]
        pyxel.blt(self.posicion_paquete_x, self.posicion_paquete_y, 0, u, v, 16, 16, 0)

