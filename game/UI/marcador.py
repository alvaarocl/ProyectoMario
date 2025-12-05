"""
Created by Álvaro Carpintero López nov 2025
Universidad Carlos III de Madrid
"""

import pyxel

class Marcador:
    def __init__(self, puntos: int = 0, fallos: int = 0, fallos_max: int = 20):
        self.__puntos = puntos
        self.__fallos = fallos
        self.__fallos_max = fallos_max

    def sumar_punto(self):
        self.__puntos += 1

    def sumar_punto_camion(self):
        self.__puntos += 10

    def sumar_fallo(self):
        self.__fallos += 1

    def reiniciar(self):
        self.__puntos = 0
        self.__fallos = 0

    def puntos(self):
        return self.__puntos

    def fallos(self):
        return self.__fallos

    def game_over(self):
       return self.__fallos >= self.__fallos_max

    def dibujar(self):
        # Dibujar puntos (arriba a la derecha)
        pyxel.blt(445,7, 0, 56, 232, 40, 16, 0)
        pyxel.text(450, 12, f"SCORE:{self.__puntos}", 0)

        # Dibujar fallos (3 cuadrados)
        x0 = 10
        y0 = 5
        tam = 15
        sep = 20
        u = 0
        v = 128
        w = 16
        h = 16

        for i in range(self.__fallos_max):
            x = x0 + i * sep
            pyxel.rect(x, y0, tam, tam, 11)
            if i + 1 > self.__fallos:
                pyxel.rect(x, y0, tam, tam, 11)  # Fallo
            else:
                pyxel.blt(x, y0, 0, u, v, w, h, 0) # Vacío

        if self.__fallos >= 3:
            pyxel.blt(10, 30, 0, 56, 208, 151, 16, 0)